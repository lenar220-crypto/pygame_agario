from tkinter import ttk, messagebox, filedialog
import tkinter as tk

import json

with open("colors.json", "r", encoding="utf-8") as file:
    data = json.load(file)

colors = []
colors = data.get("colors", colors)

color = ""
name = ""
sound = ""

def sound_select():
    global sound

    root = tk.Tk()
    root.withdraw()

    root.attributes("-topmost", True)
    #audio_types = [("аудио", "*.mp3 *.wav *.ogg")]

    file_path = filedialog.askopenfilename(title="выбери звук")

    root.destroy()

    sound = file_path.title()

def gui():
    root = tk.Tk()
    root.title = "menu"
    root.geometry("400x300")

    style = ttk.Style()
    style.theme_use("clam")

    name_label = tk.Label(root, text="введи ник")
    name_label.pack()

    entry = tk.Entry(root, width=40, justify="center")
    entry.pack()

    color_label = tk.Label(root, text="\nвыбери цвет")
    color_label.pack()

    def select(event):
        global color
        color = combo.get()

        style.configure("TCombobox", fieldbackground=color, background="white")

    combo = ttk.Combobox(root, values=colors, textvariable=color)
    combo.pack()

    root.bind("<<ComboboxSelected>>", select)

    def play():
        global name
        name = entry.get()

        if name == "" or color == "":
            tk.messagebox.showerror("ошибка", message="не написал имя или цвет")
            return

        root.destroy()
        root.quit()

        info = {
            "color": color,
            "name": name,
            "sound": sound
        }

        with open("info.json", "w", encoding="utf-8") as file:
            json.dump(info, file, indent=4, ensure_ascii=False)

    sound_button = tk.Button(root, text="выбрать звук появления", command=sound_select)
    sound_button.pack(pady=10)

    play_button = tk.Button(root, text="играть", command=play)
    play_button.pack(pady=5)

    root.mainloop()