import tkinter as tk
from tkinter import ttk
import json
import os
import time
import threading
from datetime import date

# ── Data Persistence ──────────────────────────────────────────────
DATA_FILE = "usage_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"date": str(date.today()), "count": 0}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

def get_today_data():
    data = load_data()
    if data["date"] != str(date.today()):
        data = {"date": str(date.today()), "count": 0}
        save_data(data)
    return data

# ── Q&A Database ──────────────────────────────────────────────────
QA = {
    "General Knowledge": [
        {
            "question": "What is the capital of India?",
            "keywords": ["new delhi", "delhi"],
            "answer": "The capital of India is New Delhi. It serves as the seat of all three branches of the Government of India — Executive, Legislature, and Judiciary."
        },
        {
            "question": "Who invented the telephone?",
            "keywords": ["bell", "alexander", "graham"],
            "answer": "The telephone was invented by Alexander Graham Bell in 1876. He was the first to receive a patent for it."
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "keywords": ["mars"],
            "answer": "Mars is known as the Red Planet. Its reddish color comes from iron oxide (rust) on its surface. It is the fourth planet from the Sun."
        },
        {
            "question": "Who wrote Romeo and Juliet?",
            "keywords": ["shakespeare", "william"],
            "answer": "Romeo and Juliet was written by William Shakespeare around 1594–1596. It is one of his most famous tragedies."
        },
        {
            "question": "What is the largest ocean on Earth?",
            "keywords": ["pacific"],
            "answer": "The Pacific Ocean is the largest ocean on Earth. It covers more than 165 million square kilometers and is larger than all landmasses combined."
        },
    ],
    "Technology": [
        {
            "question": "What is the full form of HTTP?",
            "keywords": ["hypertext", "transfer", "protocol"],
            "answer": "HTTP stands for HyperText Transfer Protocol. It governs how data is transferred between web browsers and servers on the internet."
        },
        {
            "question": "What is blockchain technology?",
            "keywords": ["decentralized", "ledger", "block", "chain", "bitcoin"],
            "answer": "Blockchain is a decentralized digital ledger that records transactions across many computers securely. Once recorded, data cannot be altered. It powers cryptocurrencies like Bitcoin."
        },
        {
            "question": "What is the difference between RAM and ROM?",
            "keywords": ["temporary", "permanent", "random", "read", "memory"],
            "answer": "RAM (Random Access Memory) is temporary — erased when power is off.\nROM (Read Only Memory) is permanent — holds firmware even without power."
        },
        {
            "question": "What is Artificial Intelligence?",
            "keywords": ["machine", "learn", "data", "think", "human"],
            "answer": "AI is when machines are programmed to think and learn like humans. Instead of fixed rules, AI learns from data. Examples include voice assistants, Netflix recommendations, and self-driving cars."
        },
        {
            "question": "What is cloud computing?",
            "keywords": ["internet", "server", "remote", "storage", "cloud"],
            "answer": "Cloud computing means storing and accessing data and programs over the internet instead of your local computer. Examples include Google Drive, AWS, and Microsoft Azure."
        },
    ],
    "Science": [
        {
            "question": "What is photosynthesis?",
            "keywords": ["sunlight", "light", "chlorophyll", "plant", "food", "glucose", "oxygen"],
            "answer": "Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to produce food (glucose) and release oxygen. It happens in the chloroplasts of plant cells."
        },
        {
            "question": "What is Newton's first law of motion?",
            "keywords": ["rest", "motion", "inertia", "force", "object"],
            "answer": "Newton's First Law states that an object at rest stays at rest and an object in motion stays in motion unless acted upon by an external force. This is also called the Law of Inertia."
        },
        {
            "question": "What is the speed of light?",
            "keywords": ["299", "300", "3", "km", "million", "speed"],
            "answer": "The speed of light in a vacuum is approximately 299,792,458 meters per second — roughly 300,000 km/s. Nothing in the universe can travel faster than light."
        },
        {
            "question": "Name three renewable energy sources.",
            "keywords": ["solar", "wind", "hydro", "water", "tidal", "geothermal"],
            "answer": "Three renewable energy sources are:\n1. ☀️ Solar Energy — from sunlight\n2. 💨 Wind Energy — from wind turbines\n3. 💧 Hydropower — from flowing water"
        },
        {
            "question": "What is DNA?",
            "keywords": ["deoxyribonucleic", "genetic", "gene", "hereditary", "nucleus", "chromosome"],
            "answer": "DNA stands for Deoxyribonucleic Acid. It is the molecule that carries the genetic instructions for the development, functioning, growth, and reproduction of all living organisms."
        },
    ],
    "Math": [
        {
            "question": "What is 25 × 16?",
            "keywords": ["400"],
            "answer": "25 × 16 = 400\n\nQuick trick:\n25 × 4 = 100\n100 × 4 = 400 ✅"
        },
        {
            "question": "What is the Pythagorean theorem?",
            "keywords": ["a2", "b2", "c2", "square", "hypotenuse", "right", "triangle"],
            "answer": "The Pythagorean theorem states that in a right-angled triangle:\na² + b² = c²\nwhere c is the hypotenuse (longest side) and a, b are the other two sides."
        },
        {
            "question": "What is the value of Pi (π)?",
            "keywords": ["3.14", "3.141", "22/7", "22", "circle"],
            "answer": "Pi (π) is approximately 3.14159. It is the ratio of a circle's circumference to its diameter. It is an irrational number — it goes on forever without repeating."
        },
        {
            "question": "What is a prime number?",
            "keywords": ["divisible", "1", "itself", "only", "factor", "2", "3", "5", "7"],
            "answer": "A prime number is a number greater than 1 that has no divisors other than 1 and itself. Examples: 2, 3, 5, 7, 11, 13..."
        },
        {
            "question": "What is the area of a circle?",
            "keywords": ["pi", "r2", "radius", "square", "3.14"],
            "answer": "The area of a circle is:\nA = π × r²\nWhere r is the radius of the circle and π ≈ 3.14159"
        },
    ],
    "Coding": [
        {
            "question": "What is a variable in programming?",
            "keywords": ["store", "storage", "value", "data", "container", "name"],
            "answer": "A variable is a named container that stores a value in a program. For example in Python:\nname = 'John'\nage = 25\nThe variable name holds 'John' and age holds 25."
        },
        {
            "question": "What is the difference between a list and a tuple in Python?",
            "keywords": ["mutable", "immutable", "change", "modify", "bracket", "parenthesis"],
            "answer": "A list is mutable — you can change its values after creation. [ ]\nA tuple is immutable — once created it cannot be changed. ( )\nExample:\nlist = [1, 2, 3]  # can change\ntuple = (1, 2, 3)  # cannot change"
        },
        {
            "question": "What is a loop in programming?",
            "keywords": ["repeat", "iteration", "for", "while", "again", "multiple"],
            "answer": "A loop is used to repeat a block of code multiple times.\nTwo main types in Python:\n1. for loop — repeats a fixed number of times\n2. while loop — repeats until a condition is false"
        },
        {
            "question": "What is an if-else statement?",
            "keywords": ["condition", "true", "false", "if", "else", "decision"],
            "answer": "An if-else statement lets a program make decisions.\nIf a condition is True → run one block of code\nElse → run another block\n\nExample:\nif age >= 18:\n    print('Adult')\nelse:\n    print('Minor')"
        },
        {
            "question": "What is a function in programming?",
            "keywords": ["def", "reuse", "block", "call", "return", "parameter"],
            "answer": "A function is a reusable block of code that performs a specific task.\nIn Python:\ndef greet(name):\n    return 'Hello ' + name\n\ngreet('John')  # calling the function"
        },
    ],
}

def score_attempt(attempt, answer_keywords):
    attempt_lower = attempt.lower()
    matched = sum(1 for kw in answer_keywords if kw in attempt_lower)
    ratio = matched / len(answer_keywords)
    if ratio >= 0.5:
        return "good", "🟢 Good attempt! You were on the right track. Here's the complete answer:"
    elif ratio >= 0.2:
        return "partial", "🟡 Partially correct! You got some of it. Here's the full answer:"
    else:
        return "poor", "🔴 Not quite, but great that you tried! Here's what it actually is:"

# ── App Setup ─────────────────────────────────────────────────────
DAILY_LIMIT = 5
data = get_today_data()

root = tk.Tk()
root.title("ThinkFirst — AI Discipline Tool")
root.geometry("580x780")
root.configure(bg="#1e1e2e")
root.resizable(False, False)

BG     = "#1e1e2e"
CARD   = "#2a2a3e"
ACCENT = "#7c6af7"
GREEN  = "#50fa7b"
RED    = "#ff5555"
ORANGE = "#ffb86c"
CYAN   = "#8be9fd"
WHITE  = "#f8f8f2"
GRAY   = "#44475a"
YELLOW = "#f1fa8c"

title_font = ("Segoe UI", 15, "bold")
label_font = ("Segoe UI", 10, "bold")
small_font = ("Segoe UI", 9)
chat_font  = ("Segoe UI", 10)

# ── Header ────────────────────────────────────────────────────────
header = tk.Frame(root, bg=ACCENT, pady=10)
header.pack(fill="x")

tk.Label(header, text="🧠 ThinkFirst", font=title_font,
         bg=ACCENT, fg=WHITE).pack()
tk.Label(header, text="Attempt the answer first. Then ask AI.",
         font=("Segoe UI", 9), bg=ACCENT, fg=WHITE).pack()

# ── Usage Bar ─────────────────────────────────────────────────────
bar_frame = tk.Frame(root, bg=BG, pady=6)
bar_frame.pack(fill="x", padx=16)

usage_label = tk.Label(bar_frame,
    text=f"Daily Usage: {data['count']} / {DAILY_LIMIT}",
    font=label_font, bg=BG, fg=WHITE)
usage_label.pack(anchor="w")

style = ttk.Style()
style.theme_use("default")
style.configure("TProgressbar", thickness=8,
                troughcolor=CARD, background=ACCENT)

progress = ttk.Progressbar(bar_frame, length=546,
                           mode="determinate", maximum=DAILY_LIMIT)
progress.pack(pady=3)
progress["value"] = data["count"]

# ── Category Buttons ──────────────────────────────────────────────
tk.Label(root, text="📂 Select Category:",
         font=label_font, bg=BG, fg=CYAN).pack(anchor="w", padx=16, pady=(6,2))

cat_frame = tk.Frame(root, bg=BG)
cat_frame.pack(fill="x", padx=16, pady=(0,4))

current_category = [None]
cat_buttons = {}

def select_category(cat):
    current_category[0] = cat
    for c, b in cat_buttons.items():
        b.config(bg=ACCENT if c == cat else GRAY, fg=WHITE)
    update_suggestions(cat)

def update_suggestions(cat):
    for widget in suggestion_frame.winfo_children():
        widget.destroy()
    for qa in QA[cat]:
        short = qa["question"][:60] + ("..." if len(qa["question"]) > 60 else "")
        btn = tk.Button(suggestion_frame, text=f"• {short}",
            command=lambda q=qa["question"]: fill_question(q),
            bg=BG, fg=CYAN, font=("Segoe UI", 8),
            relief="flat", anchor="w", cursor="hand2",
            wraplength=520, justify="left")
        btn.pack(anchor="w", pady=1)

def fill_question(q):
    question_box.config(state="normal")
    question_box.delete("1.0", tk.END)
    question_box.insert("1.0", q)

for cat in QA.keys():
    btn = tk.Button(cat_frame, text=cat,
        command=lambda c=cat: select_category(c),
        bg=GRAY, fg=WHITE, font=("Segoe UI", 9),
        relief="flat", padx=10, pady=5, cursor="hand2")
    btn.pack(side="left", padx=3)
    cat_buttons[cat] = btn

# ── Suggestions ───────────────────────────────────────────────────
tk.Label(root, text="💡 Suggested Questions:",
         font=label_font, bg=BG, fg=CYAN).pack(anchor="w", padx=16, pady=(4,2))

suggestion_frame = tk.Frame(root, bg=BG)
suggestion_frame.pack(fill="x", padx=16, pady=(0,4))

tk.Label(suggestion_frame, text="← Select a category above to see questions",
         font=("Segoe UI", 9, "italic"), bg=BG, fg=GRAY).pack(anchor="w")

# ── Chat Area ─────────────────────────────────────────────────────
chat_outer = tk.Frame(root, bg=BG)
chat_outer.pack(fill="both", expand=True, padx=16, pady=(4,0))

chat_scroll = tk.Scrollbar(chat_outer)
chat_scroll.pack(side="right", fill="y")

chat_area = tk.Text(chat_outer, bg=CARD, fg=WHITE,
                    font=chat_font, relief="flat",
                    wrap="word", state="disabled",
                    yscrollcommand=chat_scroll.set,
                    padx=12, pady=10, cursor="arrow", height=10)
chat_area.pack(fill="both", expand=True)
chat_scroll.config(command=chat_area.yview)

chat_area.tag_config("user_name",  foreground=CYAN,   font=("Segoe UI", 10, "bold"))
chat_area.tag_config("user_msg",   foreground=WHITE,  font=("Segoe UI", 10))
chat_area.tag_config("ai_name",    foreground=GREEN,  font=("Segoe UI", 10, "bold"))
chat_area.tag_config("ai_msg",     foreground=WHITE,  font=("Segoe UI", 10))
chat_area.tag_config("score_good", foreground=GREEN,  font=("Segoe UI", 10, "bold"))
chat_area.tag_config("score_mid",  foreground=YELLOW, font=("Segoe UI", 10, "bold"))
chat_area.tag_config("score_bad",  foreground=RED,    font=("Segoe UI", 10, "bold"))
chat_area.tag_config("typing",     foreground=ORANGE, font=("Segoe UI", 10, "italic"))
chat_area.tag_config("limit_msg",  foreground=RED,    font=("Segoe UI", 10, "bold"))
chat_area.tag_config("divider",    foreground=GRAY,   font=("Segoe UI", 8))

def append_chat(tag, text):
    chat_area.config(state="normal")
    chat_area.insert(tk.END, text, tag)
    chat_area.config(state="disabled")
    chat_area.see(tk.END)

append_chat("ai_name", "🤖 ThinkFirst AI\n")
append_chat("ai_msg",  "Hello! Select a category, pick a question, write your attempt, then submit!\n\n")

# ── Attempt Box ───────────────────────────────────────────────────
tk.Label(root, text="✏️  Your Attempt First:",
         font=label_font, bg=BG, fg=WHITE).pack(anchor="w", padx=16, pady=(8,2))

attempt_box = tk.Text(root, bg=CARD, fg=WHITE,
                      insertbackground=WHITE, font=("Segoe UI", 10),
                      relief="flat", height=3, padx=10, pady=8, wrap="word")
attempt_box.pack(fill="x", padx=16)

# ── Question Box ──────────────────────────────────────────────────
tk.Label(root, text="💬  Your Question:",
         font=label_font, bg=BG, fg=CYAN).pack(anchor="w", padx=16, pady=(6,2))

q_input_frame = tk.Frame(root, bg=BG)
q_input_frame.pack(fill="x", padx=16, pady=(0,6))

question_box = tk.Text(q_input_frame, bg=CARD, fg=WHITE,
                       insertbackground=WHITE, font=("Segoe UI", 10),
                       relief="flat", height=2, padx=10, pady=8, wrap="word")
question_box.pack(side="left", fill="x", expand=True)

# ── Submit Logic ──────────────────────────────────────────────────
def submit():
    if data["count"] >= DAILY_LIMIT:
        append_chat("limit_msg", "\n🚫 Daily limit reached! Come back tomorrow.\n")
        return

    attempt  = attempt_box.get("1.0", tk.END).strip()
    question = question_box.get("1.0", tk.END).strip()

    if not attempt:
        append_chat("score_bad", "\n❌ Please write your own attempt first!\n")
        return
    if not question:
        append_chat("score_bad", "\n❌ Please enter a question!\n")
        return
    if current_category[0] is None:
        append_chat("score_bad", "\n❌ Please select a category first!\n")
        return

    attempt_box.delete("1.0", tk.END)
    question_box.delete("1.0", tk.END)
    send_btn.config(state="disabled")

    # find matching answer
    matched_qa = None
    question_lower = question.lower()
    for qa in QA[current_category[0]]:
        if any(kw in question_lower for kw in qa["question"].lower().split()):
            matched_qa = qa
            break

    if not matched_qa:
        # fuzzy fallback
        for qa in QA[current_category[0]]:
            for word in question_lower.split():
                if len(word) > 3 and word in qa["question"].lower():
                    matched_qa = qa
                    break
            if matched_qa:
                break

    append_chat("divider",   "\n" + "─" * 55 + "\n")
    append_chat("user_name", "👤 You\n")
    append_chat("user_msg",  f"Attempt: {attempt}\nQuestion: {question}\n\n")
    append_chat("typing",    "🤖 ThinkFirst AI is thinking...\n")

    def respond():
        time.sleep(1.5)

        chat_area.config(state="normal")
        content = chat_area.get("1.0", tk.END)
        typing_pos = content.rfind("🤖 ThinkFirst AI is thinking...")
        if typing_pos != -1:
            chat_area.delete(f"1.0 + {typing_pos}c",
                             f"1.0 + {typing_pos + len('🤖 ThinkFirst AI is thinking...\n')}c")
        chat_area.config(state="disabled")

        append_chat("ai_name", "🤖 ThinkFirst AI\n")

        if not matched_qa:
            append_chat("ai_msg", "I don't have that question in my database. Try selecting a suggested question from the category!\n\n")
            send_btn.config(state="normal")
            return

        score_level, score_msg = score_attempt(attempt, matched_qa["keywords"])

        score_tag = "score_good" if score_level == "good" else (
                    "score_mid"  if score_level == "partial" else "score_bad")

        append_chat(score_tag, f"{score_msg}\n\n")
        append_chat("ai_msg",  f"{matched_qa['answer']}\n\n")

        data["count"] += 1
        save_data(data)
        progress["value"] = data["count"]
        usage_label.config(text=f"Daily Usage: {data['count']} / {DAILY_LIMIT}")

        if data["count"] >= DAILY_LIMIT:
            append_chat("limit_msg", "⚠️ Daily limit reached! Come back tomorrow.\n")
            send_btn.config(state="disabled")
            attempt_box.config(state="disabled")
            question_box.config(state="disabled")
        else:
            send_btn.config(state="normal")

    threading.Thread(target=respond, daemon=True).start()

# ── Submit Button ─────────────────────────────────────────────────
send_btn = tk.Button(root, text="Submit & Think ➤",
    command=submit, bg=ACCENT, fg=WHITE,
    font=label_font, relief="flat",
    padx=16, pady=7, cursor="hand2")
send_btn.pack(pady=(0,10))

if data["count"] >= DAILY_LIMIT:
    send_btn.config(state="disabled")
    attempt_box.config(state="disabled")
    question_box.config(state="disabled")
    append_chat("limit_msg", "🚫 Daily limit reached! Come back tomorrow.\n")

root.mainloop()