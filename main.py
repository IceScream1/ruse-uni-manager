import tkinter as tk
from tkinter import messagebox
import webbrowser
import urllib.parse
import json
import os

DATA_FILE = "subjects_data.json"

default_data = {
    # Зимен семестър 2025/2026
    "проектиране на човекомашинен интерфейс": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "облачни технологии": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "верификация и валидиране на софтуер": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "киберсигурност и защита на данните": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": False},
    "практикум интернет технологии": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},

    # Летен семестър 2024/2025
    "изкуствен интелект": {"prof": "доц. д-р Десислава Атанасова", "email": "datanasova@uni-ruse.bg", "passed": False},
    "интернет технологии": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": False},
    "вероятности и статистика": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "web дизайн и мултимедийни технологии": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "комуникативни умения": {"prof": "Елеонора Иванова", "email": "eivanova@uni-ruse.bg", "passed": False},
    "практикум по бази от данни": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},

    # Зимен семестър 2024/2025
    "компонентно ориентирано програмиране": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "компютърна графика": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "проектиране и анализ на алгоритми": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "анализ на софтуерните изисквания и спецификации": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "изследване на операциите": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": False},
    "практикум по компютърни мрежи и комуникации": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},

    # Летен семестър 2023/2024
    "компютърни мрежи и комуникации": {"prof": "проф. дн Георги Кръстев", "email": "gkrastev@ecs.uni-ruse.bg", "passed": False},
    "непроцедурно програмиране": {"prof": "доц. д-р Десислава Атанасова", "email": "datanasova@uni-ruse.bg", "passed": False},
    "тестване на софтуер": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": False},
    "бази от данни": {"prof": "доц. д-р Десислава Баева", "email": "dbaeva@uni-ruse.bg", "passed": False},
    "моделиране и анализ на софтуер": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "физическо възпитание и спорт": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},

    # Зимен семестър 2023/2024
    "основи на софтуерното инженерство": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": False},
    "структури от данни и програмиране": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "компътерен английски език": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "числени методи - 1": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "операционни системи": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "теория на кодирането": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},

    # Летен семестър 2022/2023
    "дискретни структури": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "компютърни архитектури": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "математичен анализ ii": {"prof": "доц. д-р Антоанета Михова", "email": "amihova@uni-ruse.bg", "passed": True},
    "английски език ii": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "обектно-ориентирано програмиране": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},

    # Зимен семестър 2022/2023
    "математичен анализ - 1": {"prof": "доц. д-р Антоанета Михова", "email": "amihova@uni-ruse.bg", "passed": True},
    "въведение в информатиката": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "английски език i": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "увод в програмирането": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True},
    "линейна алгебра и геометрия": {"prof": "TBD", "email": "TBD@uni-ruse.bg", "passed": True}
}

def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(default_data, f, ensure_ascii=False, indent=4)
        return default_data
    
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        saved_data = json.load(f)
        
    updated = False
    
    for key, info in saved_data.items():
        if "passed" not in info:
            info["passed"] = default_data.get(key, {}).get("passed", False)
            updated = True
        if "emailed" not in info:
            info["emailed"] = False
            updated = True

    for key, value in default_data.items():
        if key not in saved_data:
            saved_data[key] = value
            updated = True
            
    if updated:
        save_data(saved_data)
        
    return saved_data

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

class EmailApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 Ruse Uni Manager (Pro)")
        self.root.geometry("540x800")
        self.root.configure(padx=20, pady=20)
        
        self.subjects_data = load_data()

        # --- UI ELEMENTS ---
        tk.Label(root, text="Списък с предмети:", font=("Arial", 12, "bold")).pack(anchor="w")
        
        list_frame = tk.Frame(root)
        list_frame.pack(fill="both", expand=True, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.listbox = tk.Listbox(list_frame, height=12, font=("Arial", 11), selectbackground="#4CAF50", yscrollcommand=scrollbar.set)
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox.yview)
        
        self.listbox.bind('<<ListboxSelect>>', self.display_selected_info)

        self.info_frame = tk.Frame(root, pady=10)
        self.info_frame.pack(fill="x")
        
        self.lbl_prof = tk.Label(self.info_frame, text="Преподавател: ", font=("Arial", 11, "bold"), fg="#333333")
        self.lbl_prof.pack(anchor="w")
        
        self.lbl_email = tk.Label(self.info_frame, text="Имейл: ", font=("Arial", 11, "bold"), fg="#333333")
        self.lbl_email.pack(anchor="w")

        self.lbl_status = tk.Label(self.info_frame, text="Статус изпит: ", font=("Arial", 11, "bold"), fg="#333333")
        self.lbl_status.pack(anchor="w")

        self.lbl_emailed_status = tk.Label(self.info_frame, text="Имейл изпратен: ", font=("Arial", 11, "bold"), fg="#333333")
        self.lbl_emailed_status.pack(anchor="w")

        btn_frame = tk.Frame(root, pady=10)
        btn_frame.pack(fill="x")
        tk.Button(btn_frame, text="✉️ Напиши Имейл", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), command=self.send_email).pack(side="left", padx=5, expand=True, fill="x")
        tk.Button(btn_frame, text="📋 Всички Предмети", bg="#2196F3", fg="white", font=("Arial", 10, "bold"), command=self.show_all_emails).pack(side="right", padx=5, expand=True, fill="x")

        tk.Frame(root, height=2, bd=1, relief="sunken").pack(fill="x", pady=15)

        # --- ДОБАВЯНЕ/РЕДАКТИРАНЕ ---
        tk.Label(root, text="✏️ Добави или Редактирай:", font=("Arial", 12, "bold")).pack(anchor="w")
        
        tk.Label(root, text="Име на предмет:").pack(anchor="w")
        self.entry_subject = tk.Entry(root, width=50)
        self.entry_subject.pack(pady=2)

        tk.Button(root, text="🔍 Търси преподавател в Google", bg="#FF9800", fg="white", font=("Arial", 9, "bold"), command=self.search_web).pack(pady=5)

        tk.Label(root, text="Преподавател:").pack(anchor="w")
        self.entry_prof = tk.Entry(root, width=50)
        self.entry_prof.pack(pady=2)

        tk.Label(root, text="Имейл:").pack(anchor="w")
        self.entry_email = tk.Entry(root, width=50)
        self.entry_email.pack(pady=2)

        tk.Label(root, text="Статус на изпита:").pack(anchor="w", pady=(5,0))
        
        self.var_passed = tk.BooleanVar()
        self.var_passed.set(False)
        
        radio_frame = tk.Frame(root)
        radio_frame.pack(anchor="w")
        tk.Radiobutton(radio_frame, text="🎓 Взет", variable=self.var_passed, value=True, font=("Arial", 10)).pack(side="left", padx=10)
        tk.Radiobutton(radio_frame, text="❌ Не взет", variable=self.var_passed, value=False, font=("Arial", 10)).pack(side="left")

        self.var_emailed = tk.BooleanVar()
        self.var_emailed.set(False)
        tk.Checkbutton(root, text="✉️ Имейлът е изпратен", variable=self.var_emailed, font=("Arial", 10)).pack(anchor="w", pady=5)

        tk.Button(root, text="💾 Запази промените", bg="#607D8B", fg="white", font=("Arial", 10, "bold"), command=self.add_subject).pack(pady=10)
        
        self.refresh_listbox()

    # --- FUNCTIONS ---
    def custom_sort_key(self, subject):
        """
        Sorts items into specific groups based on user request:
        0 = Info ✅ and NOT Passed ❌
        1 = No Info ⌛ and NOT Passed ❌
        2 = Info ✅ and Passed 🎓
        3 = No Info ⌛ and Passed 🎓
        """
        info = self.subjects_data[subject]
        is_passed = info.get('passed', False)
        no_info = "tbd" in info['prof'].lower() or "tbd" in info['email'].lower()
        
        if not no_info and not is_passed:
            group = 0
        elif no_info and not is_passed:
            group = 1
        elif not no_info and is_passed:
            group = 2
        else: # no_info and is_passed
            group = 3
            
        return (group, subject)

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        
        # We sort the keys using our custom grouping function
        sorted_subjects = sorted(self.subjects_data.keys(), key=self.custom_sort_key)
        
        for index, subject in enumerate(sorted_subjects):
            info = self.subjects_data[subject]
            
            email_icon = "⌛" if "tbd" in info['prof'].lower() or "tbd" in info['email'].lower() else "✅"
            pass_icon = "🎓" if info.get('passed', False) else "❌"
            sent_icon = "✉️" if info.get('emailed', False) else "▪️"
            
            self.listbox.insert(tk.END, f"{email_icon} {pass_icon} {sent_icon} {subject.title()}")
            
            bg_color = "#ffffff" if index % 2 == 0 else "#f0f0f0"
            self.listbox.itemconfig(index, {'bg': bg_color})

    def get_clean_subject_name(self, raw_text):
        return raw_text.replace("✅ ", "").replace("⌛ ", "").replace("🎓 ", "").replace("❌ ", "").replace("✉️ ", "").replace("▪️ ", "").lower()

    def display_selected_info(self, event):
        selection = self.listbox.curselection()
        if selection:
            raw_text = self.listbox.get(selection[0])
            subject = self.get_clean_subject_name(raw_text)
            
            info = self.subjects_data.get(subject, {})
            self.lbl_prof.config(text=f"Преподавател: {info.get('prof', 'N/A')}")
            self.lbl_email.config(text=f"Имейл: {info.get('email', 'N/A')}")
            
            is_passed = info.get('passed', False)
            status_text = "🎓 Взет" if is_passed else "❌ Не взет (или предстои)"
            status_color = "#4CAF50" if is_passed else "#F44336"
            self.lbl_status.config(text=f"Статус изпит: {status_text}", fg=status_color)
            
            is_emailed = info.get('emailed', False)
            emailed_text = "Да" if is_emailed else "Не"
            self.lbl_emailed_status.config(text=f"Имейл изпратен: {emailed_text}")

            self.entry_subject.delete(0, tk.END)
            self.entry_subject.insert(0, subject.title())
            
            self.entry_prof.delete(0, tk.END)
            self.entry_prof.insert(0, info.get('prof', ''))
            
            self.entry_email.delete(0, tk.END)
            self.entry_email.insert(0, info.get('email', ''))
            
            self.var_passed.set(is_passed)
            self.var_emailed.set(is_emailed)

    def send_email(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Внимание", "Първо избери предмет от списъка!")
            return
            
        raw_text = self.listbox.get(selection[0])
        subject = self.get_clean_subject_name(raw_text)
        info = self.subjects_data[subject]
        
        if "tbd" in info['email'].lower():
            messagebox.showinfo("Изчакай!", "Първо трябва да намериш и запазиш имейла на преподавателя!")
            return
            
        email_address = info['email']
        email_subject = urllib.parse.quote(f"Въпрос относно дисциплината {subject.capitalize()}")
        webbrowser.open(f"mailto:{email_address}?subject={email_subject}")

    def search_web(self):
        subject = self.entry_subject.get().strip()
        if not subject:
            messagebox.showwarning("Внимание", "Моля, напиши името на предмета, за да го потърся!")
            return
        
        query = f"site:uni-ruse.bg \"{subject}\" преподавател OR email"
        url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        webbrowser.open(url)

    def add_subject(self):
        subject = self.entry_subject.get().strip().lower()
        prof = self.entry_prof.get().strip()
        email = self.entry_email.get().strip()
        is_passed = self.var_passed.get()
        is_emailed = self.var_emailed.get()

        if not subject or not prof or not email:
            messagebox.showerror("Грешка", "Моля, попълни Предмет, Преподавател и Имейл.")
            return

        self.subjects_data[subject] = {
            "prof": prof, 
            "email": email,
            "passed": is_passed,
            "emailed": is_emailed
        }
        
        save_data(self.subjects_data)
        self.refresh_listbox()
        
        self.entry_subject.delete(0, tk.END)
        self.entry_prof.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.var_passed.set(False)
        self.var_emailed.set(False)
        
        self.lbl_prof.config(text="Преподавател: ")
        self.lbl_email.config(text="Имейл: ")
        self.lbl_status.config(text="Статус изпит: ", fg="#333333")
        self.lbl_emailed_status.config(text="Имейл изпратен: ", fg="#333333")
        
        messagebox.showinfo("Успех", f"Предметът '{subject.title()}' беше запазен/обновен!")

    def show_all_emails(self):
        top = tk.Toplevel(self.root)
        top.title("Всички предмети")
        top.geometry("450x500")
        
        scrollbar = tk.Scrollbar(top)
        scrollbar.pack(side="right", fill="y")
        
        text_area = tk.Text(top, wrap="word", padx=10, pady=10, font=("Arial", 10), yscrollcommand=scrollbar.set)
        text_area.pack(expand=True, fill="both")
        scrollbar.config(command=text_area.yview)
        
        content = "--- Твоите предмети и преподаватели ---\n\n"
        
        # Sort the pop-up list exactly the same way
        sorted_subjects = sorted(self.subjects_data.keys(), key=self.custom_sort_key)
        
        for sub in sorted_subjects:
            info = self.subjects_data[sub]
            email_icon = "⌛" if "tbd" in info['prof'].lower() or "tbd" in info['email'].lower() else "✅"
            pass_icon = "🎓 Взет" if info.get('passed', False) else "❌ Не взет"
            emailed_text = "✉️ Изпратен" if info.get('emailed', False) else "▪️ Неизпратен"
            
            content += f"{email_icon} Предмет: {sub.title()}\n"
            content += f"Статус:  {pass_icon} | {emailed_text}\n"
            content += f"Преп.:   {info['prof']}\n"
            content += f"Имейл:   {info['email']}\n"
            content += "-" * 30 + "\n"
            
        text_area.insert("1.0", content)
        text_area.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = EmailApp(root)
    root.mainloop()