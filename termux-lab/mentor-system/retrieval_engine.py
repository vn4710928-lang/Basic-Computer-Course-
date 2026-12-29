import sqlite3

from pathlib import Path
from query_processor import process_query


ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "logs" / "knowledge_fts5.db"


def build_fts_query(search_terms):
    expressions = []

    for term in search_terms:
        safe_term = '"' + term.replace('"', '""') + '"'

        expressions.append(safe_term)

        if len(term) >= 3:
            expressions.append(safe_term + "*")

    return " OR ".join(expressions)


def search_knowledge(query, limit=10):
    processed = process_query(query)
    search_terms = processed["search_terms"]

    if not search_terms:
        return []

    fts_query = build_fts_query(search_terms)

    with sqlite3.connect(DB_PATH) as db:
        db.row_factory = sqlite3.Row

        rows = db.execute(
            """
            SELECT
                path,
                line_start,
                line_end,
                title,
                heading,
                content,
                bm25(chunks, 0.0, 0.0, 0.0, 8.0, 4.0, 1.0) AS score
            FROM chunks
            WHERE chunks MATCH ?
            ORDER BY score ASC
            LIMIT ?
            """,
            (fts_query, limit * 3)
        ).fetchall()

    results = []
    seen = set()

    for row in rows:
        identity = (row["path"], row["heading"])

        if identity in seen:
            continue

        seen.add(identity)

        results.append({
            "path": row["path"],
            "line_start": row["line_start"],
            "line_end": row["line_end"],
            "title": row["title"],
            "heading": row["heading"],
            "content": row["content"],
            "score": row["score"]
        })

        if len(results) >= limit:
            break

    return results


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print('Usage: python retrieval_engine.py "your question"')
        raise SystemExit(1)

    query = " ".join(sys.argv[1:])
    results = search_knowledge(query)

    print("\n===== KNOWLEDGE RETRIEVAL RESULTS =====")
    print("Query:", query)
    print("Results Found:", len(results))

    for index, result in enumerate(results, 1):
        print(f"\n--- RESULT {index} ---")
        print("Title:", result["title"])
        print("Heading:", result["heading"])
        print("Source:", result["path"])
        print(
            "Lines:",
            f'{result["line_start"]}-{result["line_end"]}'
        )
        print("BM25 Score:", round(result["score"], 4))
        print("Content:")
        print(result["content"])
