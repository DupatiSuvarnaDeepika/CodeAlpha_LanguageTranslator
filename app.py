import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text!")
        return

    try:
        lang = languages[language_var.get()]

        translated = GoogleTranslator(
            source="auto",
            target=lang
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

def copy_output():
    text = output_text.get("1.0", tk.END).strip()

    if text:
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()
        messagebox.showinfo("Success", "Copied Successfully!")

def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)

languages = {
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

root = tk.Tk()
root.title("AI Language Translator")
root.geometry("1000x750")
root.configure(bg="white")

heading = tk.Label(
    root,
    text="🌍 AI Language Translator",
    font=("Arial", 28, "bold"),
    fg="blue",
    bg="white"
)
heading.pack(pady=20)

input_label = tk.Label(
    root,
    text="Enter Text",
    font=("Arial", 14, "bold"),
    fg="black",
    bg="white"
)
input_label.pack()

input_text = tk.Text(
    root,
    height=8,
    width=80,
    font=("Arial", 12)
)
input_text.pack(pady=10)

language_label = tk.Label(
    root,
    text="Select Language",
    font=("Arial", 14, "bold"),
    fg="black",
    bg="white"
)
language_label.pack()

language_var = tk.StringVar()
language_var.set("Telugu")

dropdown = ttk.Combobox(
    root,
    textvariable=language_var,
    values=list(languages.keys()),
    state="readonly",
    width=35
)
dropdown.pack(pady=10)

translate_btn = tk.Button(
    root,
    text="Translate",
    command=translate_text,
    font=("Arial", 12, "bold"),
    width=20
)
translate_btn.pack(pady=5)

copy_btn = tk.Button(
    root,
    text="Copy Output",
    command=copy_output,
    font=("Arial", 12, "bold"),
    width=20
)
copy_btn.pack(pady=5)

clear_btn = tk.Button(
    root,
    text="Clear",
    command=clear_text,
    font=("Arial", 12, "bold"),
    width=20
)
clear_btn.pack(pady=5)

output_label = tk.Label(
    root,
    text="Translated Text",
    font=("Arial", 14, "bold"),
    fg="black",
    bg="white"
)
output_label.pack(pady=10)

output_text = tk.Text(
    root,
    height=8,
    width=80,
    font=("Arial", 12)
)
output_text.pack(pady=10)

footer = tk.Label(
    root,
    text="Developed by Suvarna Deepika | CodeAlpha Internship Project",
    font=("Arial", 10, "italic"),
    fg="gray",
    bg="white"
)
footer.pack(side="bottom", pady=10)

root.mainloop()