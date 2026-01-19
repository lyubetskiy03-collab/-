import tkinter as tk
from tkinter import ttk, messagebox

class CoffeeCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор стоимости кофе")
        self.root.geometry("500x550+500+300")
        
        # Стилизация
        self.root.configure(bg='#f5f5f5')
        
        # Создаем основной фрейм с отступами
        main_frame = tk.Frame(root, bg='#f5f5f5', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Цены (рублей)
        self.prices = {
            "coffee_types": {
                "Эспрессо": 100,
                "Американо": 120,
                "Капучино": 150,
                "Латте": 170
            },
            "sugar_options": {
                "Без сахара": 0,
                "1 ложка": 10,
                "2 ложки": 20,
                "3 ложки": 30
            },
            "milk_options": {
                "Без молока": 0,
                "Молоко": 20,
                "Сливки": 30,
                "Соевое молоко": 25
            },
            "extras": {
                "Сироп": 40,
                "Взбитые сливки": 50
            }
        }
        
        # Создаем списки с отображением цен
        self.coffee_display = self._add_prices_to_list(self.prices["coffee_types"], "кофе")
        self.sugar_display = self._add_prices_to_list(self.prices["sugar_options"], "сахара")
        self.milk_display = self._add_prices_to_list(self.prices["milk_options"], "молока")
        
        # Переменные для хранения выбора
        self.cups_var = tk.IntVar(value=1)
        self.coffee_var = tk.StringVar(value=self.coffee_display[0])  # Первый элемент списка
        self.sugar_var = tk.StringVar(value=self.sugar_display[0])
        self.milk_var = tk.StringVar(value=self.milk_display[0])
        self.syrup_var = tk.BooleanVar(value=False)
        self.cream_var = tk.BooleanVar(value=False)
        
        # Заголовок
        title_label = tk.Label(
            main_frame, 
            text="☕ Калькулятор стоимости кофе", 
            font=("Arial", 16, "bold"),
            bg='#f5f5f5',
            fg='#333'
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # 1. Количество чашек
        cups_label = tk.Label(
            main_frame, 
            text="Количество чашек:", 
            font=("Arial", 10),
            bg='#f5f5f5'
        )
        cups_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        cups_spinbox = tk.Spinbox(
            main_frame,
            from_=1,
            to=20,
            textvariable=self.cups_var,
            width=10,
            font=("Arial", 10)
        )
        cups_spinbox.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        # 2. Тип кофе
        coffee_label = tk.Label(
            main_frame, 
            text="Тип кофе:", 
            font=("Arial", 10),
            bg='#f5f5f5'
        )
        coffee_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        
        coffee_combo = ttk.Combobox(
            main_frame,
            textvariable=self.coffee_var,
            values=self.coffee_display,
            state="readonly",
            width=30,
            font=("Arial", 10)
        )
        coffee_combo.grid(row=2, column=1, sticky=tk.W, pady=5)
        
        # 3. Сахар
        sugar_label = tk.Label(
            main_frame, 
            text="Сахар:", 
            font=("Arial", 10),
            bg='#f5f5f5'
        )
        sugar_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        
        sugar_combo = ttk.Combobox(
            main_frame,
            textvariable=self.sugar_var,
            values=self.sugar_display,
            state="readonly",
            width=30,
            font=("Arial", 10)
        )
        sugar_combo.grid(row=3, column=1, sticky=tk.W, pady=5)
        
        # 4. Молоко/сливки
        milk_label = tk.Label(
            main_frame, 
            text="Молоко/сливки:", 
            font=("Arial", 10),
            bg='#f5f5f5'
        )
        milk_label.grid(row=4, column=0, sticky=tk.W, pady=5)
        
        milk_combo = ttk.Combobox(
            main_frame,
            textvariable=self.milk_var,
            values=self.milk_display,
            state="readonly",
            width=30,
            font=("Arial", 10)
        )
        milk_combo.grid(row=4, column=1, sticky=tk.W, pady=5)
        
        # 5. Дополнительные опции
        extras_label = tk.Label(
            main_frame, 
            text="Дополнительно:", 
            font=("Arial", 10),
            bg='#f5f5f5'
        )
        extras_label.grid(row=5, column=0, sticky=tk.W, pady=5)
        
        extras_frame = tk.Frame(main_frame, bg='#f5f5f5')
        extras_frame.grid(row=5, column=1, sticky=tk.W, pady=5)
        
        syrup_check = tk.Checkbutton(
            extras_frame,
            text="Сироп (+40 руб)",
            variable=self.syrup_var,
            bg='#f5f5f5',
            font=("Arial", 10)
        )
        syrup_check.pack(anchor=tk.W)
        
        cream_check = tk.Checkbutton(
            extras_frame,
            text="Взбитые сливки (+50 руб)",
            variable=self.cream_var,
            bg='#f5f5f5',
            font=("Arial", 10)
        )
        cream_check.pack(anchor=tk.W)
        
        # Разделитель
        separator = ttk.Separator(main_frame, orient='horizontal')
        separator.grid(row=6, column=0, columnspan=2, pady=20, sticky=tk.EW)
        
        # 6. Кнопка расчета
        calculate_button = tk.Button(
            main_frame,
            text="РАССЧИТАТЬ СТОИМОСТЬ",
            command=self.calculate_total,
            bg='#4CAF50',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        )
        calculate_button.grid(row=7, column=0, columnspan=2, pady=10)
        
        # 7. Поле для результата
        result_frame = tk.Frame(main_frame, bg='#e8f5e9', relief=tk.GROOVE, bd=2)
        result_frame.grid(row=8, column=0, columnspan=2, pady=20, sticky=tk.EW, padx=10)
        
        result_label = tk.Label(
            result_frame,
            text="ИТОГОВАЯ СТОИМОСТЬ:",
            font=("Arial", 12, "bold"),
            bg='#e8f5e9',
            fg='#2E7D32'
        )
        result_label.pack(pady=(10, 5))
        
        self.result_value = tk.Label(
            result_frame,
            text="0 руб",
            font=("Arial", 20, "bold"),
            bg='#e8f5e9',
            fg='#1B5E20'
        )
        self.result_value.pack(pady=(5, 10))
        
        # Кнопка деталей расчета
        details_button = tk.Button(
            main_frame,
            text="Показать детали расчета",
            command=self.show_details,
            bg='#2196F3',
            fg='white',
            font=("Arial", 10),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        details_button.grid(row=9, column=0, columnspan=2, pady=5)
        
        # Подсказка
        hint_label = tk.Label(
            main_frame,
            text="Измените параметры и нажмите 'РАССЧИТАТЬ СТОИМОСТЬ'",
            font=("Arial", 9, "italic"),
            bg='#f5f5f5',
            fg='#666'
        )
        hint_label.grid(row=10, column=0, columnspan=2, pady=10)
        
        # Авторасчет при изменении
        self._setup_auto_calculate(coffee_combo, sugar_combo, milk_combo)
    
    def _add_prices_to_list(self, items_dict, item_type):
        """Добавляет цены в скобках к элементам списка"""
        result = []
        for item, price in items_dict.items():
            if price > 0:
                if item_type == "кофе":
                    result.append(f"{item} ({price} руб)")
                elif item_type == "сахара":
                    result.append(f"{item} (+{price} руб)")
                elif item_type == "молока":
                    result.append(f"{item} (+{price} руб)")
            else:
                result.append(item)
        return result
    
    def _setup_auto_calculate(self, coffee_combo, sugar_combo, milk_combo):
        """Настраивает автоматический пересчет при изменении значений"""
        def auto_calc(event=None):
            self.calculate_total()
        
        # Привязываем события изменения
        coffee_combo.bind('<<ComboboxSelected>>', auto_calc)
        sugar_combo.bind('<<ComboboxSelected>>', auto_calc)
        milk_combo.bind('<<ComboboxSelected>>', auto_calc)
        
        # Для чекбоксов и спиннера
        self.syrup_var.trace('w', lambda *args: auto_calc())
        self.cream_var.trace('w', lambda *args: auto_calc())
        self.cups_var.trace('w', lambda *args: auto_calc())
    
    def _extract_name_from_display(self, display_text):
        """Извлекает оригинальное название из строки с ценой в скобках"""
        if '(' in display_text:
            return display_text.split('(')[0].strip()
        return display_text
    
    def _extract_price_from_display(self, display_text, item_type):
        """Извлекает цену из строки с ценой в скобках"""
        if '(' in display_text and ')' in display_text:
            # Ищем число в скобках
            import re
            match = re.search(r'\(([^)]+)\)', display_text)
            if match:
                price_text = match.group(1)
                # Извлекаем только цифры
                numbers = re.findall(r'\d+', price_text)
                if numbers:
                    return int(numbers[0])
        
        # Если цена не указана, ищем в словаре
        name = self._extract_name_from_display(display_text)
        if item_type == "coffee":
            return self.prices["coffee_types"].get(name, 0)
        elif item_type == "sugar":
            return self.prices["sugar_options"].get(name, 0)
        elif item_type == "milk":
            return self.prices["milk_options"].get(name, 0)
        return 0
    
    def calculate_total(self):
        """Рассчитать общую стоимость"""
        try:
            cups = self.cups_var.get()
            
            # Извлекаем названия и цены из отображаемых строк
            coffee_display = self.coffee_var.get()
            sugar_display = self.sugar_var.get()
            milk_display = self.milk_var.get()
            
            coffee_name = self._extract_name_from_display(coffee_display)
            sugar_name = self._extract_name_from_display(sugar_display)
            milk_name = self._extract_name_from_display(milk_display)
            
            # Получаем цены
            coffee_price = self._extract_price_from_display(coffee_display, "coffee")
            sugar_price = self._extract_price_from_display(sugar_display, "sugar")
            milk_price = self._extract_price_from_display(milk_display, "milk")
            
            # Дополнительные опции
            extra_price = 0
            extra_items = []
            if self.syrup_var.get():
                extra_price += self.prices["extras"]["Сироп"]
                extra_items.append("Сироп")
            if self.cream_var.get():
                extra_price += self.prices["extras"]["Взбитые сливки"]
                extra_items.append("Взбитые сливки")
            
            # Общая стоимость
            total = (coffee_price + sugar_price + milk_price + extra_price) * cups
            
            # Обновляем отображение результата
            self.result_value.config(text=f"{total} руб")
            
            # Сохраняем данные для детализации
            self.last_calculation = {
                "cups": cups,
                "coffee_type": coffee_name,
                "coffee_display": coffee_display,
                "sugar": sugar_name,
                "sugar_display": sugar_display,
                "milk": milk_name,
                "milk_display": milk_display,
                "has_syrup": self.syrup_var.get(),
                "has_cream": self.cream_var.get(),
                "extra_items": extra_items,
                "total": total,
                "coffee_price": coffee_price,
                "sugar_price": sugar_price,
                "milk_price": milk_price,
                "extra_price": extra_price,
                "price_per_cup": coffee_price + sugar_price + milk_price + extra_price
            }
            
        except Exception as e:
            # В случае ошибки просто не обновляем результат
            pass
    
    def show_details(self):
        """Показать детали расчета"""
        if not hasattr(self, 'last_calculation'):
            messagebox.showinfo("Информация", "Сначала выполните расчет стоимости!")
            return
        
        details = self.last_calculation
        
        message = f"""
        📋 ДЕТАЛИ РАСЧЕТА
        {'=' * 40}
        
        📊 Параметры заказа:
        {'=' * 40}
        
        ☕ Тип кофе: {details['coffee_display']}
        🔢 Количество чашек: {details['cups']} шт
        🍬 Сахар: {details['sugar_display']}
        🥛 Молоко: {details['milk_display']}
        
        """
        
        if details['extra_items']:
            message += f"""
        ➕ Дополнительно:
        """
            for item in details['extra_items']:
                price = self.prices["extras"][item]
                message += f"   • {item} (+{price} руб)\n"
        else:
            message += "        ➕ Дополнительно: Нет\n"
        
        message += f"""
        {'=' * 40}
        
        💰 Расчет стоимости одной чашки:
        {'=' * 40}
        
        • Кофе: {details['coffee_price']} руб
        • Сахар: {details['sugar_price']} руб
        • Молоко: {details['milk_price']} руб
        • Дополнительно: {details['extra_price']} руб
        {'-' * 30}
        Итого за 1 чашку: {details['price_per_cup']} руб
        
        {'=' * 40}
        
        🧮 Общий расчет:
        {'=' * 40}
        
        {details['price_per_cup']} руб × {details['cups']} шт = {details['total']} руб
        
        {'=' * 40}
        💵 ИТОГОВАЯ СТОИМОСТЬ: {details['total']} руб
        {'=' * 40}
        """
        
        # Создаем окно с деталями
        details_window = tk.Toplevel(self.root)
        details_window.title("Детали расчета")
        details_window.geometry("450x500")
        details_window.configure(bg='white')
        
        # Текст с деталями
        text_widget = tk.Text(details_window, wrap=tk.WORD, font=("Courier", 10), 
                             bg='white', fg='#333', padx=10, pady=10)
        text_widget.insert(tk.END, message)
        text_widget.config(state=tk.DISABLED)  # Только для чтения
        
        # Полоса прокрутки
        scrollbar = tk.Scrollbar(details_window, command=text_widget.yview)
        text_widget.config(yscrollcommand=scrollbar.set)
        
        # Кнопка закрытия
        close_button = tk.Button(details_window, text="Закрыть", 
                                command=details_window.destroy,
                                bg='#f44336', fg='white',
                                font=("Arial", 10, "bold"),
                                padx=20, pady=5)
        
        # Размещение
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        close_button.pack(pady=10)

def main():
    root = tk.Tk()
    app = CoffeeCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()