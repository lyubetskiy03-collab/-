import tkinter as tk
from tkinter import ttk
from tkinter import font as tkfont

class PersonalInfoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Персональная информация")
        self.root.geometry("500x500")
        self.root.configure(bg="#f0f0f0")
        
        # Настройка шрифтов
        self.title_font = tkfont.Font(family="Arial", size=14, weight="bold")
        self.normal_font = tkfont.Font(family="Arial", size=10)
        
        self.create_widgets()
    
    def create_widgets(self):
        # Заголовок
        title_label = tk.Label(
            self.root, 
            text="Введите ваши данные", 
            font=self.title_font,
            bg="#f0f0f0"
        )
        title_label.pack(pady=15)
        
        # -------------------- 1. COMBOBOX ДЛЯ ВЫБОРА ПРЕДУСТАНОВЛЕННЫХ ИМЕН --------------------
        combobox_frame = tk.Frame(self.root, bg="#f0f0f0")
        combobox_frame.pack(pady=10)
        
        tk.Label(
            combobox_frame, 
            text="Выберите шаблон:", 
            font=self.normal_font,
            bg="#f0f0f0"
        ).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        
        # Создаем ComboBox с предустановленными именами и фамилиями
        self.presets = [
            "Иван Иванов",
            "Анна Петрова", 
            "Сергей Смирнов",
            "Мария Сидорова",
            "Алексей Кузнецов",
            "Елена Васильева",
            "Дмитрий Попов",
            "Ольга Михайлова"
        ]
        
        self.combo = ttk.Combobox(
            combobox_frame, 
            values=self.presets,
            width=25,
            font=self.normal_font,
            state="readonly"
        )
        self.combo.grid(row=0, column=1, padx=5, pady=5)
        self.combo.bind('<<ComboboxSelected>>', self.on_combo_select)
        
        # Кнопка очистки выбора ComboBox (опционально)
        clear_combo_btn = tk.Button(
            combobox_frame,
            text="Очистить",
            font=self.normal_font,
            command=self.clear_combo_selection
        )
        clear_combo_btn.grid(row=0, column=2, padx=5, pady=5)
        
        # Фрейм для имени и фамилии
        name_frame = tk.Frame(self.root, bg="#f0f0f0")
        name_frame.pack(pady=10)
        
        # Имя
        tk.Label(
            name_frame, 
            text="Имя:", 
            font=self.normal_font,
            bg="#f0f0f0"
        ).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        
        self.name_entry = tk.Entry(
            name_frame, 
            width=25,
            font=self.normal_font
        )
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)
        # -------------------- 3. ПРИВЯЗКА К СОБЫТИЮ ВВОДА СИМВОЛА --------------------
        self.name_entry.bind('<KeyRelease>', self.update_greeting)
        
        # Фамилия
        tk.Label(
            name_frame, 
            text="Фамилия:", 
            font=self.normal_font,
            bg="#f0f0f0"
        ).grid(row=1, column=0, padx=5, pady=5, sticky="e")
        
        self.surname_entry = tk.Entry(
            name_frame, 
            width=25,
            font=self.normal_font
        )
        self.surname_entry.grid(row=1, column=1, padx=5, pady=5)
        # -------------------- 3. ПРИВЯЗКА К СОБЫТИЮ ВВОДА СИМВОЛА --------------------
        self.surname_entry.bind('<KeyRelease>', self.update_greeting)
        
        # Приветствие
        self.greeting_label = tk.Label(
            self.root, 
            text="Введите имя и фамилию",
            font=tkfont.Font(family="Arial", size=11, slant="italic"),
            bg="#f0f0f0",
            fg="blue"
        )
        self.greeting_label.pack(pady=10)
        
        # Создаем фрейм для отчества и CheckBox
        self.patronymic_check_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.patronymic_check_frame.pack(pady=10)
        
        # -------------------- 2. CHECKBOX ДЛЯ ОТЧЕСТВА --------------------
        self.check_var = tk.BooleanVar(value=False)
        self.checkbox = tk.Checkbutton(
            self.patronymic_check_frame,
            text="Нет Отчества",
            variable=self.check_var,
            font=self.normal_font,
            bg="#f0f0f0",
            command=self.toggle_patronymic
        )
        self.checkbox.grid(row=0, column=0, padx=(0, 20), pady=5, sticky="w")
        
        # Фрейм для поля отчества
        self.patronymic_frame = tk.Frame(self.patronymic_check_frame, bg="#f0f0f0")
        self.patronymic_frame.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(
            self.patronymic_frame, 
            text="Отчество:", 
            font=self.normal_font,
            bg="#f0f0f0"
        ).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        
        self.patronymic_entry = tk.Entry(
            self.patronymic_frame, 
            width=20,
            font=self.normal_font,
            state="normal"
        )
        self.patronymic_entry.grid(row=0, column=1, padx=5, pady=5)
        # -------------------- 3. ПРИВЯЗКА К СОБЫТИЮ ВВОДА СИМВОЛА --------------------
        self.patronymic_entry.bind('<KeyRelease>', self.update_greeting)
        
        # Возраст (Spinner)
        age_frame = tk.Frame(self.root, bg="#f0f0f0")
        age_frame.pack(pady=15)
        
        tk.Label(
            age_frame, 
            text="Ваш возраст:", 
            font=self.normal_font,
            bg="#f0f0f0"
        ).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        
        # Создаем Spinbox для возраста - устанавливаем значение через конструктор
        self.age_spinbox = tk.Spinbox(
            age_frame,
            from_=0,
            to=120,
            width=10,
            font=self.normal_font,
            command=self.update_info_panel
        )
        self.age_spinbox.grid(row=0, column=1, padx=5, pady=5)
        
        # Устанавливаем начальное значение правильно
        self.age_spinbox.delete(0, tk.END)
        self.age_spinbox.insert(0, "18")
        
        # Привязываем события для Spinbox
        self.age_spinbox.bind('<<Increment>>', self.update_info_panel)
        self.age_spinbox.bind('<<Decrement>>', self.update_info_panel)
        self.age_spinbox.bind('<KeyRelease>', self.update_info_panel)
        
        # Информационная панель
        self.info_frame = tk.Frame(self.root, bg="#e0e0e0", relief=tk.RAISED, bd=2)
        self.info_frame.pack(pady=15, padx=20, fill=tk.BOTH, expand=True)
        
        self.info_text = tk.Text(
            self.info_frame,
            height=6,
            font=self.normal_font,
            bg="#f9f9f9",
            wrap=tk.WORD
        )
        self.info_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.info_text.insert(tk.END, "Здесь будет отображаться ваша информация.\n")
        self.info_text.config(state=tk.DISABLED)
        
        # Статусная строка
        self.status_label = tk.Label(
            self.root,
            text="Готов к работе",
            font=tkfont.Font(family="Arial", size=9),
            bg="#f0f0f0",
            fg="gray"
        )
        self.status_label.pack(pady=5)
        
        # Инициализируем информационную панель
        self.update_info_panel()
    
    def on_combo_select(self, event=None):
        """Обработчик выбора из ComboBox"""
        selected = self.combo.get()
        if selected:
            # Разделяем имя и фамилию
            parts = selected.split()
            if len(parts) >= 2:
                self.name_entry.delete(0, tk.END)
                self.surname_entry.delete(0, tk.END)
                self.name_entry.insert(0, parts[0])
                self.surname_entry.insert(0, parts[1])
                
                # Обновляем статус
                self.status_label.config(
                    text=f"Выбрано: {selected}",
                    fg="green"
                )
                
                # Обновляем приветствие и информацию
                self.update_greeting()
    
    def clear_combo_selection(self):
        """Очистка выбора ComboBox"""
        self.combo.set('')
        self.status_label.config(text="Выбор очищен", fg="blue")
    
    def update_greeting(self, event=None):
        """Обновляет приветствие при вводе имени и фамилии"""
        name = self.name_entry.get().strip()
        surname = self.surname_entry.get().strip()
        
        if name and surname:
            greeting = f"Привет, {name} {surname}!"
            self.greeting_label.config(text=greeting, fg="darkgreen")
        elif name:
            self.greeting_label.config(text=f"Привет, {name}!", fg="darkgreen")
        elif surname:
            self.greeting_label.config(text=f"Привет, {surname}!", fg="darkgreen")
        else:
            self.greeting_label.config(text="Введите имя и фамилию", fg="blue")
        
        # Обновляем информационную панель
        self.update_info_panel()
        
        # Обновляем статус
        if name or surname:
            self.status_label.config(
                text=f"Введено: {name} {surname}".strip(),
                fg="darkblue"
            )
    
    def toggle_patronymic(self):
        """Показывает или скрывает поле для отчества"""
        if self.check_var.get():  # Если галочка установлена (Нет Отчества)
            # Делаем поле отчества неактивным и серым
            self.patronymic_entry.config(state='disabled', bg='#e0e0e0')
            self.patronymic_entry.delete(0, tk.END)
            # Меняем текст CheckBox для обратного действия
            self.checkbox.config(text="Есть Отчество")
        else:  # Если галочка снята
            # Возвращаем нормальное состояние полю отчества
            self.patronymic_entry.config(state='normal', bg='white')
            # Возвращаем оригинальный текст
            self.checkbox.config(text="Нет Отчества")
        
        # Обновляем статус
        status_text = "Отчество отключено" if self.check_var.get() else "Отчество включено"
        self.status_label.config(text=status_text, fg="purple")
        
        self.update_info_panel()
    
    def update_info_panel(self, event=None):
        """Обновляет информационную панель со всеми данными"""
        name = self.name_entry.get().strip()
        surname = self.surname_entry.get().strip()
        patronymic = self.patronymic_entry.get().strip()
        
        try:
            age = int(self.age_spinbox.get())
        except ValueError:
            age = 18
            self.age_spinbox.delete(0, tk.END)
            self.age_spinbox.insert(0, "18")
        
        # Формируем текст
        info = " ВАША ПЕРСОНАЛЬНАЯ ИНФОРМАЦИЯ:\n"
        info += "=" * 40 + "\n\n"
        
        # Информация о имени
        if name and surname:
            full_name = f"{surname} {name}"
            if patronymic and not self.check_var.get() and self.patronymic_entry['state'] == 'normal':
                full_name += f" {patronymic}"
            info += f" ФИО: {full_name}\n"
        elif name or surname:
            info += f" Имя/Фамилия: {name} {surname}\n".strip()
        else:
            info += " Имя/Фамилия: не указаны\n"
        
        info += "\n"
        
        # Информация о возрасте
        info += f" Возраст: {age} лет\n"
        
        # Возрастная группа
        if age < 18:
            age_group = " Ребенок/подросток"
        elif age < 30:
            age_group = " Молодой взрослый"
        elif age < 60:
            age_group = " Взрослый"
        else:
            age_group = " Пенсионер"
        info += f" Возрастная группа: {age_group}\n"
        
        info += "\n"
        
        # Информация об отчестве
        if self.check_var.get() or self.patronymic_entry['state'] == 'disabled':
            info += " Отчество:  отключено\n"
        elif patronymic:
            info += f" Отчество:  {patronymic}\n"
        else:
            info += " Отчество:  поле пустое\n"
        
        info += "\n" + "=" * 40
        
        # Обновляем текстовое поле
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(tk.END, info)
        self.info_text.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = PersonalInfoApp(root)
    root.mainloop()