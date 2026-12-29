import sqlite3
from pathlib import Path

from document_parser import parse_markdown


ROOT = Path(__file__).resolve().parent
COURSE_ROOT = ROOT.parent.parent
DB_PATH = ROOT / "logs" / "knowledge_fts5.db"

COURSE_FOLDERS = [
    "lessons",
    "practical",
    "reference",
    "docs",
    "resources",
]


def get_course_files():
    files = []

    for folder in COURSE_FOLDERS:
        directory = COURSE_ROOT / folder

        if directory.exists():
            files.extend(directory.rglob("*.md"))

    return sorted(files)


def initialize_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS file_state (
                path TEXT PRIMARY KEY,
                mtime INTEGER NOT NULL,
                size INTEGER NOT NULL
            )
        """)

        db.commit()


def refresh_index():
    initialize_database()

    files = get_course_files()

    indexed = 0
    skipped = 0
    removed = 0

    with sqlite3.connect(DB_PATH) as db:
        db.execute("BEGIN")

        existing = {
            row[0]
            for row in db.execute(
                "SELECT path FROM file_state"
            )
        }

        current = set()

        for file_path in files:
            relative_path = file_path.relative_to(
                COURSE_ROOT
            ).as_posix()

            current.add(relative_path)

            stat = file_path.stat()
            mtime = stat.st_mtime_ns
            size = stat.st_size

            previous = db.execute(
                """
                SELECT mtime, size
                FROM file_state
                WHERE path = ?
                """,
                (relative_path,)
            ).fetchone()

            if previous == (mtime, size):
                skipped += 1
                continue

            chunks = parse_markdown(file_path)

            db.execute(
                "DELETE FROM chunks WHERE path = ?",
                (relative_path,)
            )

            db.executemany(
                """
                INSERT INTO chunks (
                    path,
                    line_start,
                    line_end,
                    title,
                    heading,
                    content
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        relative_path,
                        chunk["line_start"],
                        chunk["line_end"],
                        chunk["title"],
                        chunk["heading"],
                        chunk["content"],
                    )
                    for chunk in chunks
                ]
            )

            db.execute(
                """
                INSERT INTO file_state(path, mtime, size)
                VALUES (?, ?, ?)
                ON CONFLICT(path)
                DO UPDATE SET
                    mtime = excluded.mtime,
                    size = excluded.size
                """,
                (relative_path, mtime, size)
            )

            indexed += 1

        deleted = existing - current

        for relative_path in deleted:
            db.execute(
                "DELETE FROM chunks WHERE path = ?",
                (relative_path,)
            )

            db.execute(
                "DELETE FROM file_state WHERE path = ?",
                (relative_path,)
            )

            removed += 1

        db.commit()

    return {
        "files_found": len(files),
        "files_indexed": indexed,
        "files_skipped": skipped,
        "files_removed": removed,
    }


if __name__ == "__main__":
    result = refresh_index()

    print("\n===== KNOWLEDGE INDEX REFRESH =====")

    for key, value in result.items():
        print(f"{key}: {value}")

    with sqlite3.connect(DB_PATH) as db:
        count = db.execute(
            "SELECT COUNT(*) FROM chunks"
        ).fetchone()[0]

    print("Total Indexed Topics:", count)
