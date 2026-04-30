# ThinkFirst — AI Usage Limiter & Discipline Tool

## Project Overview
ThinkFirst is a desktop application built using Python that promotes 
critical thinking among students by limiting their dependency on AI tools. 
Instead of directly giving answers, it first asks the user to attempt 
the question themselves. Only after writing their own attempt does the 
AI respond — and each response counts toward a daily usage limit.

The goal is simple: Think before you ask.

---

## Problem Statement
Students today heavily rely on AI tools like ChatGPT, Claude, and Gemini 
for even the simplest questions. This kills critical thinking, reduces 
learning, and creates a dependency that hurts long term skill building.
ThinkFirst solves this by putting a friction layer between the user and 
the AI answer.

---

## Features
- Category based question selection (General Knowledge, Technology, 
  Science, Math, Coding)
- User must write their own attempt before seeing the AI answer
- Smart keyword matching gives attempt feedback:
    * "Good attempt! Here's the full answer"
    * "Partially correct! Here's more detail"
    * "Not quite, but here's what it actually is"
- Daily usage limit with progress bar
- Typing animation to simulate real AI response
- Data saved locally using JSON (resets every day automatically)
- Clean dark themed chat interface built with Tkinter

---

## How It Works
1. User opens the application
2. User selects a category from the top buttons
3. Suggested questions appear for that category
4. User types their own attempt in the attempt box
5. User types their question in the question box
6. User clicks Submit
7. App matches attempt keywords against the correct answer
8. Gives a score — Good / Partial / Not quite
9. Shows the full AI answer with a typing delay
10. Usage counter increases by 1
11. Once daily limit is reached, app locks until the next day

---

## Technologies Used
| Technology | Purpose                        |
|------------|-------------------------------|
| Python 3   | Core programming language      |
| Tkinter    | GUI / Desktop interface        |
| JSON       | Local data storage             |
| Threading  | Typing animation effect        |
| DateTime   | Daily limit reset logic        |

---

## Why These Technologies?
- Tkinter is built into Python — no installation needed
- JSON is lightweight and perfect for saving small local data
- Threading allows the typing animation to run without freezing the UI
- No external APIs or cloud services needed — fully offline

---

## Project Structure
ThinkFirst/
│
├── thinkfirst.py       # Main application code
├── usage_data.json     # Auto generated — stores daily usage count
├── screenshot.png      # App interface screenshot
└── README.md           # This file

---

## How To Run
1. Make sure Python 3 is installed on your system
2. No extra libraries needed — everything is built into Python
3. Open terminal or command prompt
4. Navigate to the project folder
5. Run this command:

python thinkfirst.py

---

## Screenshots
![ThinkFirst Interface](screenshot.png)

---

## Limitations
- Questions and answers are hardcoded — not connected to a live AI
- Works offline only
- Daily limit resets based on system date — can be bypassed by 
  changing system date (known limitation for a mini project scope)

---

## Future Scope
- Connect to a real AI API for live answers
- Add user login so limit cannot be bypassed
- Weekly progress report and streak tracking
- Mobile version using Kivy or Flutter

---

## Conclusion
ThinkFirst demonstrates how a simple tool built with basic Python 
can address a real behavioral problem. It is not about blocking AI — 
it is about building the habit of thinking first. Even a small friction 
layer can make a big difference in how people approach problem solving.

---
