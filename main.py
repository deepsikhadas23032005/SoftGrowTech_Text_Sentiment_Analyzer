import tkinter as tk
from tkinter import messagebox
from sentiment_analyzer import analyze_sentiment


def run_analysis():
    # Get text from input box
    text = text_input.get("1.0", tk.END).strip()

    # Check if empty
    if not text:
        messagebox.showwarning("Empty Input", "Please enter some text first!")
        return

    # Call the analysis function
    sentiment, avg_score, vader_scores = analyze_sentiment(text)

    # Display sentiment result
    result_label.config(text=f"Sentiment:  {sentiment}")

    # Display score
    score_label.config(text=f"Overall Score:  {avg_score}  (range: -1.0 to +1.0)")

    # Display VADER breakdown
    breakdown_label.config(
        text=f"Positive: {vader_scores['pos']}   |   "
             f"Negative: {vader_scores['neg']}   |   "
             f"Neutral: {vader_scores['neu']}"
    )

    # Color code the result
    if "Positive" in sentiment:
        result_label.config(fg="#27ae60")
    elif "Negative" in sentiment:
        result_label.config(fg="#e74c3c")
    else:
        result_label.config(fg="#f39c12")


# ── Main Window Setup ──────────────────────────────────
root = tk.Tk()
root.title("Text Sentiment Analyzer")
root.geometry("620x480")
root.resizable(False, False)
from PIL import Image, ImageTk

# Background image setup
bg_image = Image.open("background.png")
bg_image = bg_image.resize((620, 480), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
bg_label.lower()
# ── Title Label ────────────────────────────────────────
title_label = tk.Label(
    root,
    text="Text Sentiment Analyzer",
    font=("Arial", 18, "bold"),
    bg="#f5f6fa",
    fg="#2d3436"
)
title_label.pack(pady=20)

# ── Instruction Label ──────────────────────────────────
tk.Label(
    root,
    text="Enter your text below:",
    font=("Arial", 11),
    bg="#f5f6fa",
    fg="#636e72"
).pack()

# ── Text Input Box ─────────────────────────────────────
text_input = tk.Text(
    root,
    height=6,
    width=65,
    font=("Arial", 11),
    relief="solid",
    bd=1,
    padx=8,
    pady=8
)
text_input.pack(pady=10)

# ── Analyze Button ─────────────────────────────────────
analyze_btn = tk.Button(
    root,
    text="Analyze Sentiment",
    font=("Arial", 12, "bold"),
    bg="#8e44ad",
    fg="white",
    padx=15,
    pady=8,
    relief="flat",
    cursor="hand2",
    command=run_analysis
)
analyze_btn.pack(pady=5)

# Grow effect on hover
def on_enter(e):
    analyze_btn.config(font=("Arial", 14, "bold"))

def on_leave(e):
    analyze_btn.config(font=("Arial", 12, "bold"))

analyze_btn.bind("<Enter>", on_enter)
analyze_btn.bind("<Leave>", on_leave)

root.bind("<Return>", lambda event: run_analysis())

# ── Result Label ───────────────────────────────────────
result_label = tk.Label(
    root,
    text="Sentiment:  —",
    font=("Arial", 15, "bold"),
    bg="#f5f6fa",
    fg="#2d3436"
)
result_label.pack(pady=10)

# ── Score Label ────────────────────────────────────────
score_label = tk.Label(
    root,
    text="Overall Score:  —",
    font=("Arial", 11),
    bg="#f5f6fa",
    fg="#2d3436"
)
score_label.pack()

# ── VADER Breakdown Label ──────────────────────────────
breakdown_label = tk.Label(
    root,
    text="Positive: —   |   Negative: —   |   Neutral: —",
    font=("Arial", 10),
    bg="#f5f6fa",
    fg="#636e72"
)
breakdown_label.pack(pady=8)

# ── Start the window ───────────────────────────────────
root.mainloop()
