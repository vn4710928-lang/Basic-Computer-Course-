import ast
import operator
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COURSE_ROOT = ROOT.parent.parent

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculator(expression):
    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value
            if isinstance(node, ast.BinOp) and type(node.op) in OPS:
                left = evaluate(node.left)
                right = evaluate(node.right)
                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Power limit exceeded")
                return OPS[type(node.op)](left, right)
            if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
                return OPS[type(node.op)](evaluate(node.operand))
            raise ValueError("Unsupported mathematical expression")

        return str(evaluate(tree))
    except Exception as error:
        return f"Calculation Error: {error}"


def file_explorer(folder="."):
    target = (ROOT / folder).resolve()

    if target != ROOT and ROOT not in target.parents:
        return "Access denied: Project boundary exceeded."

    if not target.is_dir():
        return "Directory not found."

    return "\n".join(
        f"{'[DIR]' if item.is_dir() else '[FILE]'} {item.name}"
        for item in sorted(target.iterdir())
        if item.name not in ("__pycache__", "engine", "models")
    ) or "Directory is empty."


def knowledge_search(keyword):
    """Search the complete local GitHub course repository."""
    folders = ["lessons", "practical", "reference", "docs", "resources"]
    terms = [
        word.lower()
        for word in re.findall(r"[a-zA-Z0-9]+", keyword)
        if len(word) > 2
    ]

    if not terms:
        return "कृपया खोजने के लिए कोई विषय या शब्द लिखें।"

    results = []

    for folder in folders:
        base = COURSE_ROOT / folder
        if not base.is_dir():
            continue

        for file in base.rglob("*"):
            if not file.is_file() or file.suffix.lower() not in (".md", ".txt"):
                continue

            try:
                lines = file.read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeError):
                continue

            for number, line in enumerate(lines, 1):
                text = line.strip()
                if not text:
                    continue

                lower = text.lower()
                score = sum(term in lower for term in terms)

                if score:
                    relative = file.relative_to(COURSE_ROOT)
                    results.append(
                        (score, f"{relative}:{number}: {text}")
                    )

    results.sort(key=lambda item: item[0], reverse=True)

    if not results:
        return "इस विषय की जानकारी Repository में नहीं मिली।"

    output = [
        "Repository Knowledge Results:",
        f"Search: {keyword}",
        f"Matches: {len(results)}",
        ""
    ]

    output.extend(item[1] for item in results[:30])
    return "\n".join(output)


def command_helper(command):
    explanations = {
        "pwd": "वर्तमान Working Directory दिखाता है।",
        "ls": "Directory की Files और Folders दिखाता है।",
        "cd": "एक Directory से दूसरी Directory में जाने के लिए।",
        "mkdir": "नई Directory बनाने के लिए।",
        "touch": "नई खाली File बनाने के लिए।",
        "cp": "File या Directory की Copy बनाने के लिए।",
        "mv": "File या Directory को Move या Rename करने के लिए।",
        "cat": "File का Text देखने के लिए।",
        "grep": "Text में किसी शब्द या Pattern को खोजने के लिए।",
        "find": "Files और Directories खोजने के लिए।",
    }
    name = command.strip().split()[0] if command.strip() else ""
    return explanations.get(
        name,
        "इस Command की जानकारी अभी Knowledge Base में उपलब्ध नहीं है।"
    )


TOOLS = {
    "calculator": calculator,
    "file_explorer": file_explorer,
    "knowledge_search": knowledge_search,
    "command_helper": command_helper,
}


def run_tool(name, argument=""):
    tool = TOOLS.get(name)
    if tool is None:
        return "Unknown Tool"
    return tool(argument)


if __name__ == "__main__":
    print("Offline Teacher Tool System")
    print("Course Repository:", COURSE_ROOT)
    print("Available Tools:", ", ".join(TOOLS))
