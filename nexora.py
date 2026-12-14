import json
import os
import random
from datetime import date

VERSION = "5.0 ULTIMATE"
DB = "data/user.json"

P = "\033[95m"
C = "\033[96m"
G = "\033[92m"
Y = "\033[93m"
R = "\033[91m"
W = "\033[97m"
X = "\033[0m"
B = "\033[1m"

def defaults():
    return {
        "username": "Student",
        "xp": 0,
        "lessons": [],
        "quizzes": [],
        "answers": 0,
        "correct": 0,
        "missions": [],
        "streak": 0,
        "last_login": "",
        "achievements": []
    }

def load():
    os.makedirs("data", exist_ok=True)

    if os.path.exists(DB):
        try:
            with open(DB, encoding="utf-8") as f:
                d = json.load(f)
        except (OSError, ValueError):
            d = defaults()
    else:
        d = defaults()

    for k, v in defaults().items():
        d.setdefault(k, v)

    return d

user = load()

def save():
    temp = DB + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(user, f, indent=4, ensure_ascii=False)
    os.replace(temp, DB)

def clear():
    os.system("clear")

def title(text):
    print(P + B)
    print("╔" + "═" * 44 + "╗")
    print("║" + text.center(44) + "║")
    print("╚" + "═" * 44 + "╝" + X)

def pause():
    input("\nEnter bosing...")

def get_level():
    return user["xp"] // 100 + 1

def add_xp(amount):
    old = get_level()
    user["xp"] += amount
    save()
    print(G + f"\n+{amount} XP!" + X)

    if get_level() > old:
        print(Y + B + f"LEVEL UP! LEVEL {get_level()}" + X)

COURSES = {
    "English": [
        ("Knowledge", "Bilim"),
        ("Achievement", "Yutuq"),
        ("Improve", "Yaxshilamoq"),
        ("Opportunity", "Imkoniyat"),
        ("Confidence", "Ishonch")
    ],
    "Mathematics": [
        ("25 x 4", "100"),
        ("144 / 12", "12"),
        ("15 + 37", "52"),
        ("Square of 12", "144")
    ],
    "History": [
        ("Amir Temur tug'ilgan yil", "1336"),
        ("Bobur asos solgan imperiya", "Boburiylar"),
        ("Mirzo Ulug'bek sohasi", "Astronomiya")
    ],
    "Programming": [
        ("Python nima?", "Dasturlash tili"),
        ("print() vazifasi", "Ma'lumot chiqarish"),
        ("input() vazifasi", "Ma'lumot qabul qilish")
    ]
}

TESTS = {
    "English": [
        ("Knowledge?", ["Bilim", "Pul", "Uy"], 1),
        ("Opportunity?", ["Imkoniyat", "Kitob", "Daraxt"], 1),
        ("Improve?", ["Yomonlash", "Yaxshilash", "Yugurish"], 2)
    ],
    "Mathematics": [
        ("18 + 24 = ?", ["40", "42", "44"], 2),
        ("12 x 12 = ?", ["124", "144", "154"], 2),
        ("81 / 9 = ?", ["8", "9", "10"], 2)
    ],
    "History": [
        ("Amir Temur tug'ilgan yil?", ["1336", "1405", "1220"], 1),
        ("Boburiylar asoschisi?", ["Bobur", "Ulug'bek", "Navoiy"], 1),
        ("Ulug'bek kim?", ["Astronom", "Sarkarda", "Shoir"], 1)
    ],
    "Programming": [
        ("Python nima?", ["Til", "Telefon", "Brauzer"], 1),
        ("print() nima qiladi?", ["Chiqaradi", "O'chiradi", "Yopadi"], 1),
        ("input() nima qiladi?", ["Ma'lumot oladi", "Rasm chizadi", "O'chiradi"], 1)
    ]
}

def mentor():
    clear()
    title("NEXORA AI MENTOR")
    print("Offline Mentor | back = chiqish")

    while True:
        q = input(C + "\nYou: " + X).lower().strip()

        if q == "back":
            return

        if not q:
            continue

        if any(x in q for x in ["salom", "hello", "hi"]):
            a = "Salom! Bugun nimani o'rganamiz?"
        elif "python" in q or "program" in q:
            a = "Python — universal dasturlash tili."
        elif "english" in q or "ingliz" in q:
            a = "Har kuni yangi so'zlarni gaplarda ishlatib o'rgan."
        elif "math" in q or "matematika" in q:
            a = "Matematikada mantiq va muntazam mashq muhim."
        elif "history" in q or "tarix" in q:
            a = "Tarix o'tmishdagi voqealarni o'rganadi."
        elif "help" in q or "yordam" in q:
            a = "English, Math, History va Programming haqida so'rang."
        else:
            a = "Bu savol mening offline bazamda yo'q."

        print(G + "NEXORA: " + a + X)

def learning():
    subjects = list(COURSES)

    while True:
        clear()
        title("LEARNING HUB")

        for i, s in enumerate(subjects, 1):
            mark = " ✓" if s in user["lessons"] else ""
            print(f"{i}. {s}{G + mark + X}")

        print("5. Back")
        ch = input("\nTanlov: ")

        if ch == "5":
            return

        if ch not in ("1", "2", "3", "4"):
            continue

        subject = subjects[int(ch)-1]
        clear()
        title(subject.upper())

        for question, answer in COURSES[subject]:
            print(C + question + X + " = " + G + answer + X)

        if subject not in user["lessons"]:
            if input("\nDars tugadimi? (ha/yo'q): ").lower() in ("ha", "yes", "y"):
                user["lessons"].append(subject)
                add_xp(10)

        pause()

def quiz():
    subjects = list(TESTS)

    while True:
        clear()
        title("SMART QUIZ")

        for i, s in enumerate(subjects, 1):
            print(f"{i}. {s}")

        print("5. Back")
        ch = input("\nTanlov: ")

        if ch == "5":
            return

        if ch not in ("1", "2", "3", "4"):
            continue

        subject = subjects[int(ch)-1]
        questions = random.sample(TESTS[subject], len(TESTS[subject]))
        score = 0

        for q, options, correct in questions:
            clear()
            title(subject.upper())
            print(q)

            for i, option in enumerate(options, 1):
                print(f"{i}. {option}")

            try:
                answer = int(input("\nJavob: "))
            except ValueError:
                answer = 0

            user["answers"] += 1

            if answer == correct:
                score += 1
                user["correct"] += 1
                print(G + "To'g'ri!" + X)
            else:
                print(R + "Noto'g'ri!" + X)

            save()

        print(f"\nNatija: {score}/3")

        if score >= 2 and subject not in user["quizzes"]:
            user["quizzes"].append(subject)
            add_xp(20)
        elif score >= 2:
            print(Y + "Bu fan uchun XP oldin olingan." + X)

        pause()

def missions():
    today = date.today().isoformat()

    if user["last_login"] != today:
        user["last_login"] = today
        user["missions"] = []
        save()

    tasks = [
        "Bir darsni tugat",
        "Bir quizni bajar",
        "AI Mentor bilan suhbatlash"
    ]

    while True:
        clear()
        title("DAILY MISSIONS")

        for i, task in enumerate(tasks, 1):
            mark = "✓" if str(i) in user["missions"] else "○"
            print(f"{i}. {task} [{mark}]")

        print("4. Back")
        ch = input("\nTanlov: ")

        if ch == "4":
            return

        if ch not in ("1", "2", "3"):
            continue

        if ch in user["missions"]:
            print(Y + "Bu vazifa bajarilgan." + X)
            pause()
            continue

        if ch == "1":
            learning()
            completed = len(user["lessons"]) > 0
        elif ch == "2":
            quiz()
            completed = len(user["quizzes"]) > 0
        else:
            mentor()
            completed = True

        if completed:
            user["missions"].append(ch)
            add_xp(5)
            pause()

def profile():
    clear()
    title("STUDENT PROFILE")

    total = user["answers"]
    accuracy = user["correct"] / total * 100 if total else 0

    print("Name:", user["username"])
    print("Level:", get_level())
    print("XP:", user["xp"])
    print("Lessons:", len(user["lessons"]))
    print("Quizzes:", len(user["quizzes"]))
    print("Total answers:", total)
    print(f"Accuracy: {accuracy:.1f}%")

    pause()

def achievements():
    clear()
    title("ACHIEVEMENTS")

    items = [
        ("First Lesson", len(user["lessons"]) >= 1),
        ("First Quiz", len(user["quizzes"]) >= 1),
        ("Explorer", len(user["lessons"]) >= 4),
        ("Quiz Master", len(user["quizzes"]) >= 4),
        ("50 XP", user["xp"] >= 50),
        ("100 XP", user["xp"] >= 100)
    ]

    for name, unlocked in items:
        print(name, G + "UNLOCKED" + X if unlocked else Y + "LOCKED" + X)

    pause()

def home():
    while True:
        clear()
        title("NEXORA 5.0 ULTIMATE")
        print(C + "       LEARN. THINK. EVOLVE." + X)
        print(f"\nStudent: {user['username']}")
        print(f"XP: {user['xp']} | LEVEL: {get_level()}")
        print("\n1. AI Mentor")
        print("2. Learning Hub")
        print("3. Smart Quiz")
        print("4. Daily Missions")
        print("5. Student Profile")
        print("6. Achievements")
        print("7. Exit")

        ch = input("\nChoose: ").strip()

        if ch == "1":
            mentor()
        elif ch == "2":
            learning()
        elif ch == "3":
            quiz()
        elif ch == "4":
            missions()
        elif ch == "5":
            profile()
        elif ch == "6":
            achievements()
        elif ch == "7":
            save()
            print(G + "NEXORA: Progress saved. Goodbye!" + X)
            return
        else:
            print(R + "Invalid choice!" + X)

if __name__ == "__main__":
    try:
        home()
    except KeyboardInterrupt:
        save()
        print("\nProgress saved!")
