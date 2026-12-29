import sqlite3
import subprocess
import re
from pathlib import Path
from datetime import datetime
from toolbox import run_tool

ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "models" / "teacher.gguf"
ENGINE = ROOT / "engine" / "build" / "bin" / "llama-completion"
DB = ROOT / "logs" / "learning.db"

SYSTEM = """तुम एक Personal IT Teacher हो।
सरल हिंदी देवनागरी और English Technical Terms में समझाओ।
छोटे वाक्यों और आसान उदाहरणों का उपयोग करो।
विद्यार्थी को Basic Computer, Linux और IT सिखाओ।
गलत जानकारी मत बनाओ। जानकारी न हो तो साफ बताओ।
"""

DB.parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB)
conn.execute("""
CREATE TABLE IF NOT EXISTS chat (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    time TEXT,
    role TEXT,
    message TEXT
)
""")
conn.execute("""
CREATE TABLE IF NOT EXISTS student_profile (
    key TEXT PRIMARY KEY,
    value TEXT
)
""")
conn.commit()


def get_name():
    result = conn.execute(
        "SELECT value FROM student_profile WHERE key='name'"
    ).fetchone()

    if result:
        return result[0]

    while True:
        name = input("Student Name: ").strip()
        if name:
            conn.execute(
                "INSERT OR REPLACE INTO student_profile VALUES ('name', ?)",
                (name,)
            )
            conn.commit()
            return name
        print("कृपया अपना नाम दर्ज करें।")


def change_name():
    name = input("नया Student Name: ").strip()
    if name:
        conn.execute(
            "INSERT OR REPLACE INTO student_profile VALUES ('name', ?)",
            (name,)
        )
        conn.commit()
        print("Student Name अपडेट हो गया:", name)
    else:
        print("नाम खाली नहीं हो सकता।")


def save(role, message):
    conn.execute(
        "INSERT INTO chat (time, role, message) VALUES (?, ?, ?)",
        (datetime.now().isoformat(timespec="seconds"), role, message)
    )
    conn.commit()


def history():
    rows = conn.execute(
        "SELECT time, role, message FROM chat ORDER BY id DESC LIMIT 10"
    ).fetchall()

    print("\n===== LAST 10 MESSAGES =====")
    for time, role, message in reversed(rows):
        print(f"\n[{time}] {role}: {message}")


def use_tool(question):
    expression = question.strip()

    if re.fullmatch(r"[0-9+\-*/().% ]+", expression) and any(
        op in expression for op in "+-*/%"
    ):
        return "Calculator", run_tool("calculator", expression)

    lower = question.lower()

    file_triggers = [
        "files dikhao", "फाइल दिखाओ", "फोल्डर दिखाओ",
        "डायरेक्टरी दिखाओ", "project files"
    ]

    if any(word in lower for word in file_triggers):
        return "File Explorer", run_tool("file_explorer", ".")

    search_triggers = [
        "खोजो", "ढूंढो", "search notes", "नोट्स खोजो"
    ]

    if any(word in lower for word in search_triggers):
        keyword = question
        for word in search_triggers:
            keyword = keyword.replace(word, "")
        return "Knowledge Search", run_tool(
            "knowledge_search", keyword.strip()
        )

    commands = [
        "pwd", "ls", "cd", "mkdir", "touch",
        "cp", "mv", "cat", "grep", "find"
    ]

    if any(word in lower for word in [
        "command", "कमांड", "क्या करता", "का उपयोग", "का मतलब"
    ]):
        for command in commands:
            if re.search(r"\b" + re.escape(command) + r"\b", lower):
                return "Command Helper", run_tool(
                    "command_helper", command
                )

    return None


def ask(question):
    result = use_tool(question)

    if result:
        tool_name, answer = result
        print(f"\\n[{tool_name}]")
        print(answer)
        save("Student", question)
        save("Teacher", str(answer))
        return

    print("\\nTeacher: Repository में जानकारी खोज रहा हूँ...")

    context = run_tool("knowledge_search", question)

    if not context.startswith("Repository Knowledge Results:"):
        answer = "इस सवाल का उत्तर हमारी GitHub Repository के Course Material में नहीं मिला। कृपया दूसरा विषय पूछें।"
        print("\\nTeacher:", answer)
        save("Student", question)
        save("Teacher", answer)
        return

    prompt = f"""विद्यार्थी का सवाल: {question}

नीचे हमारे Course Material से मिली जानकारी है:
{context[:10000]}

निर्देश:
1. केवल दी गई जानकारी के आधार पर उत्तर दो।
2. आसान हिंदी देवनागरी में समझाओ।
3. Technical Terms English में रखो।
4. सरल उदाहरण दो।
5. जानकारी से बाहर की बातें मत बनाओ।

अब विद्यार्थी के सवाल का उत्तर दो:"""

    try:
        process = subprocess.run(
            [
                str(ENGINE),
                "-m", str(MODEL),
                "-sys", SYSTEM,
                "-p", prompt,
                "-n", "160",
                "-c", "2048",
                "-t", "2",
                "-st",
                "--no-display-prompt"
            ],
            capture_output=True,
            text=True,
            timeout=180
        )

        answer = process.stdout.strip()

        if process.returncode != 0:
            print("\\nTeacher: Model चलाने में समस्या आई।")
            print(process.stderr[-1500:])
            return

        if not answer:
            answer = "अभी उत्तर तैयार नहीं हो पाया।"

        print("\\nTeacher:", answer)
        save("Student", question)
        save("Teacher", answer)

    except subprocess.TimeoutExpired:
        print("\\nTeacher: जवाब देने में समय अधिक लग रहा है।")
    except Exception as error:
        print("\\nTeacher: Error:", error)


def main():
    print("\n================================")
    print("   OFFLINE PERSONAL IT TEACHER")
    print("================================")

    name = get_name()

    print(f"\nStudent Name: {name}")
    print(f"\nTeacher: नमस्ते {name}! आज क्या सीखना चाहेंगे?")
    print("\nCommands: /history | /name | /help | /exit")

    while True:
        question = input("\nYou: ").strip()

        if not question:
            continue

        if question == "/exit":
            print("\nTeacher: आज के अभ्यास के लिए धन्यवाद!")
            break

        elif question == "/history":
            history()

        elif question == "/name":
            change_name()

        elif question == "/help":
            print("""
/history  - पिछली बातचीत देखें
/name     - विद्यार्थी का नाम बदलें
/help     - Commands की जानकारी
/exit     - Teacher बंद करें
            """)

        else:
            ask(question)


if __name__ == "__main__":
    main()
    conn.close()
