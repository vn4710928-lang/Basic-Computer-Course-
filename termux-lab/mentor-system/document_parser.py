import re
from pathlib import Path


def parse_markdown(file_path):
    file_path = Path(file_path)
    lines = file_path.read_text(encoding="utf-8").splitlines()

    title = file_path.stem
    heading_stack = []
    chunks = []

    current_lines = []
    line_start = None
    line_end = None
    code_fence = None

    def save_chunk():
        nonlocal current_lines, line_start, line_end

        content = "\n".join(current_lines).strip()

        if content:
            heading = " > ".join(
                item for item in heading_stack if item
            ) or "Introduction"

            chunks.append({
                "path": str(file_path),
                "line_start": line_start,
                "line_end": line_end,
                "title": title,
                "heading": heading,
                "content": content
            })

        current_lines = []
        line_start = None
        line_end = None

    for number, line in enumerate(lines, start=1):

        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)

        if fence_match:
            marker = fence_match.group(1)

            if code_fence is None:
                code_fence = marker[0]
            elif marker[0] == code_fence:
                code_fence = None

            if line_start is None:
                line_start = number

            line_end = number
            current_lines.append(line)
            continue

        if code_fence is not None:
            if line_start is None:
                line_start = number

            line_end = number
            current_lines.append(line)
            continue

        heading_match = re.match(
            r"^(#{1,6})\s+(.+?)\s*#*\s*$", line
        )

        if heading_match:
            save_chunk()

            level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()

            if level == 1:
                title = heading_text
                heading_stack = []
            else:
                heading_stack = heading_stack[:level - 2]
                heading_stack.append(heading_text)

            continue

        if line.strip():
            if line_start is None:
                line_start = number

            line_end = number
            current_lines.append(line)

        elif current_lines and current_lines[-1] != "":
            current_lines.append("")

    save_chunk()

    return chunks


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python document_parser.py <markdown-file>")
        raise SystemExit(1)

    results = parse_markdown(sys.argv[1])

    print("\n" + "=" * 60)
    print("DOCUMENT PARSER V2")
    print("=" * 60)
    print(f"Total Topics: {len(results)}")

    for index, chunk in enumerate(results, start=1):
        print(f"\n{'-' * 60}")
        print(f"TOPIC {index}: {chunk['heading']}")
        print(f"TITLE: {chunk['title']}")
        print(f"SOURCE: {chunk['path']}")
        print(
            f"LINES: {chunk['line_start']}-{chunk['line_end']}"
        )
        print("-" * 60)
        print(chunk["content"])

    print("\n" + "=" * 60)
    print("PARSER TEST COMPLETED")
    print("=" * 60)
