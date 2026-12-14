import json
import os
import random
from datetime import date

FILE = "progress.json"

P = "\033[95m"
C = "\033[96m"
G = "\033[92m"
Y = "\033[93m"
R = "\033[91m"
X = "\033[0m"
B = "\033[1m"

def fresh():
    return {
        "xp": 0,
        "lessons": [],
        "quizzes": [],
        "answers": 0,
        "correct": 0,
        "missions": [],
        "daily_date": ""
    }

def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, encoding="utf-8") as f:
                d = json.load(f)
        except (ValueError, OSError):
            d = fresh()
    else:
        d = fresh()

    defaults = fresh()
    for k, v in defaults.items():
        d.setdefault(k, v)

    if isinstance(d["lessons"], int):
        d["lessons"] = ["Old lesson"] * d["lessons"]

    if not isinstance(d["lessons"], list):
        d["lessons"] = []
    if not isinstance(d["quizzes"], list):
        d["quizzes"] = []
    if not isinstance(d["missions"], list):
        d["missions"] = []

    return d

data = load()

def save():
    temp = FILE + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    os.replace(temp, FILE)

def clear():
    os.system("clear")

def header(title):
    print(P + B)
    print("╔" + "═" * 38 + "╗")
    print("║" + title.center(38) + "║")
    print("╚" + "═" * 38 + "╝" + X)

def pause():
    input("\nDavom etish uchun Enter...")

def level():
    return data["xp"] // 50 + 1

def award(points):
    old = level()
    data["xp"] += points
    save()
    print(G + f"\n+{points} XP!" + X)
    if level() > old:
        print(Y + B + f"LEVEL UP! Level {level()}" + X)

LESSONS = {
    "English": [
        ("Hello", "Salom"),
        ("Thank you", "Rahmat"),
        ("Knowledge", "Bilim"),
        ("Improve", "Yaxshilamoq"),
        ("Success", "Muvaffaqiyat"),
        ("Believe", "Ishonmoq")
    ],
    "Mathematics": [
        ("12 + 18", "30"),
        ("9 x 7", "63"),
        ("144 / 12", "12"),
        ("Square of 8", "64"),
        ("25 x 4", "100")
    ],
    "History": [
        ("Amir Temur tug'ilgan yil", "1336"),
        ("Temuriylar davrining mashhur markazi", "Samarqand"),
        ("Bobur asos solgan imperiya", "Boburiylar"),
        ("Mirzo Ulug'bek sohasi", "Astronomiya")
    ],
    "Programming": [
        ("Python nima?", "Dasturlash tili"),
        ("print() nima qiladi?", "Ma'lumot chiqaradi"),
        ("input() nima qiladi?", "Ma'lumot qabul qiladi"),
        ("len() nima qaytaradi?", "Uzunlik")
    ]
}

QUIZZES = {
    "English": [
        ("Apple tarjimasi?", ["Olma", "Non", "Suv"], 1),
        ("Book tarjimasi?", ["Qalam", "Kitob", "Uy"], 2),
        ("Thank you tarjimasi?", ["Salom", "Rahmat", "Xayr"], 2),
        ("Beautiful tarjimasi?", ["Chiroyli", "Tez", "Katta"], 1),
        ("Knowledge tarjimasi?", ["Pul", "Bilim", "Vaqt"], 2)
    ],
    "Mathematics": [
        ("15 + 27 = ?", ["32", "42", "52"], 2),
        ("12 x 8 = ?", ["86", "96", "108"], 2),
        ("144 / 12 = ?", ["10", "11", "12"], 3),
        ("9 x 9 = ?", ["18", "81", "72"], 2),
        ("25 x 4 = ?", ["100", "90", "110"], 1)
    ],
    "History": [
        ("Amir Temur tug'ilgan yil?", ["1336", "1405", "1220"], 1),
        ("Bobur asos solgan sulola?", ["Temuriylar", "Boburiylar", "Usmonlilar"], 2),
        ("Ulug'bek kim bo'lgan?", ["Astronom", "Shoir", "Savdogar"], 1),
        ("Jaloliddin Manguberdi kim?", ["Sarkarda", "Rassom", "Tabib"], 1),
        ("Temuriylar markazi?", ["Samarqand", "London", "Rim"], 1)
    ],
    "Programming": [
        ("Python nima?", ["Dasturlash tili", "Brauzer", "Telefon"], 1),
        ("print() vazifasi?", ["O'chirish", "Chiqarish", "Saqlash"], 2),
        ("2 + 2 = ?", ["3", "4", "5"], 2),
        ("input() vazifasi?", ["Ma'lumot olish", "Rasm chizish", "O'chirish"], 1),
        ("len() vazifasi?", ["Uzunlik", "Rang", "Vaqt"], 1)
    ]
}

def mentor():
    clear()
    header("AI MENTOR")
    print("Offline bilim yordamchisi.")
    print("Chiqish uchun back yoz.")

    while True:
        q = input(C + "\nYou: " + X).lower().strip()

        if q == "back":
            return

        if not q:
            continue

        if any(w in q for w in ["salom", "hello", "hi"]):
            a = "Salom! Bugun nimani o'rganamiz?"
        elif any(w in q for w in ["python", "kod", "program"]):
            a = "Python — dasturlash tili. print('Hello') ekranga Hello chiqaradi."
        elif any(w in q for w in ["english", "ingliz"]):
            a = "Har kuni 5 ta yangi inglizcha so'z o'rgan."
        elif any(w in q for w in ["math", "matematika"]):
            a = "Matematikani muntazam misol yechish orqali o'rgan."
        elif any(w in q for w in ["history", "tarix"]):
            a = "Tarix o'tmish voqealarini o'rganadi."
        elif any(w in q for w in ["help", "yordam"]):
            a = "English, Mathematics, History yoki Programming haqida so'ra."
        else:
            a = "Bu savol hali offline bazamda yo'q."

        print(G + "NEXORA: " + a + X)

def learning():
    subjects = list(LESSONS)

    while True:
        clear()
        header("LEARNING HUB")

        for i, s in enumerate(subjects, 1):
            mark = " ✓" if s in data["lessons"] else ""
            print(f"{i}. {s}{G + mark + X}")

        print("5. Back")
        ch = input("\nFan: ")

        if ch == "5":
            return

        if ch not in ("1", "2", "3", "4"):
            continue

        s = subjects[int(ch) - 1]
        clear()
        header(s.upper())

        for q, a in LESSONS[s]:
            print(C + q + X + " = " + G + a + X)

        if s not in data["lessons"]:
            done = input("\nDarsni tugatdingmi? (ha/yo'q): ").lower()

            if done in ("ha", "yes", "y"):
                data["lessons"].append(s)
                award(10)
        else:
            print(Y + "\nBu dars oldin tugatilgan." + X)

        pause()

def quiz_center():
    subjects = list(QUIZZES)

    while True:
        clear()
        header("QUIZ CENTER")

        for i, s in enumerate(subjects, 1):
            mark = " ✓" if s in data["quizzes"] else ""
            print(f"{i}. {s}{G + mark + X}")

        print("5. Back")
        ch = input("\nQuiz: ")

        if ch == "5":
            return

        if ch not in ("1", "2", "3", "4"):
            continue

        s = subjects[int(ch) - 1]
        questions = random.sample(QUIZZES[s], len(QUIZZES[s]))
        score = 0

        for i, (q, opts, correct) in enumerate(questions, 1):
            clear()
            header(f"{s.upper()} {i}/5")
            print("\n" + q)

            for j, option in enumerate(opts, 1):
                print(f"{j}. {option}")

            try:
                ans = int(input("\nJavob: "))
            except ValueError:
                ans = 0

            data["answers"] += 1

            if ans == correct:
                score += 1
                data["correct"] += 1
                print(G + "To'g'ri!" + X)
            else:
                print(R + "Noto'g'ri. Javob: " + opts[correct - 1] + X)

            save()

        print(f"\nNatija: {score}/5")

        if score >= 3 and s not in data["quizzes"]:
            data["quizzes"].append(s)
            award(20)
        elif score >= 3:
            print(Y + "Bu fan uchun XP oldin olingan." + X)
        else:
            print("Kamida 3 ta to'g'ri javob kerak.")

        pause()

def daily_missions():
    today = date.today().isoformat()

    if data["daily_date"] != today:
        data["daily_date"] = today
        data["missions"] = []
        save()

    tasks = [
        "Learning Hub'da bir darsni tugat",
        "Quiz Center'da bir quizni bajar",
        "AI Mentor bilan suhbatlash"
    ]

    while True:
        clear()
        header("DAILY MISSIONS")

        for i, task in enumerate(tasks, 1):
            mark = " ✓" if str(i) in data["missions"] else ""
            print(f"{i}. {task}{G + mark + X}")

        print("4. Back")
        ch = input("\nTanlov: ")

        if ch == "4":
            return

        if ch not in ("1", "2", "3"):
            continue

        if ch in data["missions"]:
            print(Y + "Bu vazifa bajarilgan." + X)
            pause()
            continue

        if ch == "1":
            learning()
            completed = any(s in data["lessons"] for s in LESSONS)
        elif ch == "2":
            quiz_center()
            completed = len(data["quizzes"]) > 0
        else:
            mentor()
            completed = True

        if completed:
            data["missions"].append(ch)
            save()
            print(G + "Vazifa belgilandi!" + X)
            award(5)
            pause()

def progress():
    clear()
    header("MY PROGRESS")

    xp = data["xp"]
    current = xp % 50
    filled = int(current / 50 * 20)
    bar = "█" * filled + "░" * (20 - filled)

    total = data["answers"]
    accuracy = (data["correct"] / total * 100) if total else 0

    print(f"\nXP: {xp}")
    print(f"LEVEL: {level()}")
    print(f"Lessons: {len(data['lessons'])}")
    print(f"Quizzes: {len(data['quizzes'])}/4")
    print(f"Answers: {total}")
    print(f"Accuracy: {accuracy:.1f}%")
    print(f"\n[{G}{bar}{X}] {current}/50 XP")

    pause()

def achievements():
    clear()
    header("ACHIEVEMENTS")

    items = [
        ("First Lesson", len(data["lessons"]) >= 1),
        ("First Quiz", len(data["quizzes"]) >= 1),
        ("Explorer", len(data["lessons"]) >= 4),
        ("Quiz Master", len(data["quizzes"]) >= 4),
        ("50 XP Club", data["xp"] >= 50),
        ("100 XP Club", data["xp"] >= 100)
    ]

    for name, unlocked in items:
        status = G + "UNLOCKED" + X if unlocked else Y + "LOCKED" + X
        print(f"{name:20} {status}")

    pause()

def home():
    while True:
        clear()
        header("NEXORA v1.0")
        print(C + "       LEARN. THINK. EVOLVE." + X)
        print(f"\nXP: {data['xp']}   LEVEL: {level()}")
        print("\n1. AI Mentor")
        print("2. Learning Hub")
        print("3. Quiz Center")
        print("4. Daily Missions")
        print("5. My Progress")
        print("6. Achievements")
        print("7. Exit")

        ch = input("\nChoose: ").strip()

        if ch == "1":
            mentor()
        elif ch == "2":
            learning()
        elif ch == "3":
            quiz_center()
        elif ch == "4":
            daily_missions()
        elif ch == "5":
            progress()
        elif ch == "6":
            achievements()
        elif ch == "7":
            save()
            clear()
            print(P + "NEXORA — Learn. Think. Evolve." + X)
            print("Progress saved. Goodbye!")
            break
        else:
            print(R + "Noto'g'ri tanlov!" + X)
            input("Enter...")

if __name__ == "__main__":
    try:
        home()
    except KeyboardInterrupt:
        save()
        print("\nProgress saqlandi!")
