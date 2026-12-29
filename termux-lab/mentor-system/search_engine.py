import re
import sqlite3
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COURSE_ROOT = ROOT.parent.parent
INDEX_DB = ROOT / "logs" / "knowledge_index.db"

SEARCH_FOLDERS = [
    "lessons", "practical", "reference", "docs", "resources"
]

STOPWORDS = {
    "the", "and", "for", "are", "was", "were", "what",
    "how", "why", "with", "from", "this", "that",
    "क्या", "है", "होता", "होती", "होते", "और",
    "में", "का", "की", "के", "को", "से", "एक",
    "बताओ", "समझाओ", "मुझे", "कैसे", "किस", "हैं"
}


def tokenize(text):
    text = unicodedata.normalize("NFC", text.lower())
    words = []
    current = []

    for char in text:
        category = unicodedata.category(char)

        if category.startswith(("L", "M", "N")):
            current.append(char)
        else:
            if current:
                word = "".join(current)
                if len(word) > 1 and word not in STOPWORDS:
                    words.append(word)
                current = []

    if current:
        word = "".join(current)
        if len(word) > 1 and word not in STOPWORDS:
            words.append(word)

    return list(dict.fromkeys(words))


def get_course_files():
    files = []

    for folder in SEARCH_FOLDERS:
        base = COURSE_ROOT / folder

        if base.is_dir():
            files.extend(
                file for file in base.rglob("*")
                if file.is_file()
                and file.suffix.lower() in (".md", ".txt")
            )

    return sorted(files)


def initialize_database(db):
    db.executescript("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY,
            path TEXT NOT NULL,
            line INTEGER NOT NULL,
            content TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS tokens (
            token TEXT NOT NULL,
            doc_id INTEGER NOT NULL,
            UNIQUE(token, doc_id)
        );

        CREATE TABLE IF NOT EXISTS file_state (
            path TEXT PRIMARY KEY,
            mtime INTEGER,
            size INTEGER
        );

        CREATE INDEX IF NOT EXISTS idx_tokens_token
        ON tokens(token);

        CREATE INDEX IF NOT EXISTS idx_documents_path
        ON documents(path);
    """)


def refresh_index():
    INDEX_DB.parent.mkdir(parents=True, exist_ok=True)

    files = get_course_files()
    current = {}

    for file in files:
        try:
            stat = file.stat()
            relative = str(file.relative_to(COURSE_ROOT))
            current[relative] = (stat.st_mtime_ns, stat.st_size)
        except OSError:
            continue

    indexed = 0
    removed = 0

    with sqlite3.connect(INDEX_DB) as db:
        initialize_database(db)

        old = {
            row[0]: (row[1], row[2])
            for row in db.execute(
                "SELECT path, mtime, size FROM file_state"
            )
        }

        for path in set(old) - set(current):
            db.execute(
                "DELETE FROM tokens WHERE doc_id IN "
                "(SELECT id FROM documents WHERE path=?)",
                (path,)
            )
            db.execute("DELETE FROM documents WHERE path=?", (path,))
            db.execute("DELETE FROM file_state WHERE path=?", (path,))
            removed += 1

        for path, state in current.items():
            if old.get(path) == state:
                continue

            db.execute(
                "DELETE FROM tokens WHERE doc_id IN "
                "(SELECT id FROM documents WHERE path=?)",
                (path,)
            )
            db.execute("DELETE FROM documents WHERE path=?", (path,))
            db.execute("DELETE FROM file_state WHERE path=?", (path,))

            try:
                lines = (COURSE_ROOT / path).read_text(
                    encoding="utf-8"
                ).splitlines()
            except (OSError, UnicodeError):
                continue

            for number, line in enumerate(lines, 1):
                content = line.strip()

                if not content:
                    continue

                cursor = db.execute(
                    "INSERT INTO documents(path,line,content) "
                    "VALUES(?,?,?)",
                    (path, number, content)
                )

                doc_id = cursor.lastrowid

                db.executemany(
                    "INSERT OR IGNORE INTO tokens(token,doc_id) "
                    "VALUES(?,?)",
                    [
                        (word, doc_id)
                        for word in tokenize(content)
                    ]
                )

            mtime, size = state
            db.execute(
                "INSERT INTO file_state(path,mtime,size) VALUES(?,?,?)",
                (path, mtime, size)
            )

            indexed += 1

        db.commit()

    return indexed, removed


def knowledge_search(query, limit=12):
    terms = tokenize(query)

    if not terms:
        return "कृपया खोजने के लिए कोई विषय या शब्द लिखें।"

    indexed, removed = refresh_index()
    placeholders = ",".join("?" for _ in terms)

    with sqlite3.connect(INDEX_DB) as db:
        rows = db.execute(f"""
            SELECT
                d.path,
                d.line,
                d.content,
                COUNT(DISTINCT t.token) AS matched
            FROM tokens t
            JOIN documents d ON d.id = t.doc_id
            WHERE t.token IN ({placeholders})
            GROUP BY d.id
            ORDER BY matched DESC, LENGTH(d.content) ASC
            LIMIT ?
        """, (*terms, limit)).fetchall()

    if not rows:
        return (
            "इस विषय की जानकारी Repository में नहीं मिली।\n"
            f"Search Keywords: {', '.join(terms)}"
        )

    output = [
        "Repository Knowledge Results:",
        f"Search: {query}",
        f"Keywords: {', '.join(terms)}",
        f"Matches: {len(rows)}",
        f"Files Indexed: {indexed}",
        f"Files Removed: {removed}",
        ""
    ]

    for path, line, content, score in rows:
        output.append(
            f"[Relevance: {score}] {path}:{line}: {content}"
        )

    return "\n".join(output)


if __name__ == "__main__":
    import sys
    import time

    query = " ".join(sys.argv[1:]).strip()

    if not query:
        query = "Computer क्या होता है?"

    started = time.perf_counter()
    result = knowledge_search(query)
    elapsed = (time.perf_counter() - started) * 1000

    print(result)
    print(f"\nSearch Time: {elapsed:.2f} ms")
