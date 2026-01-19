# Калькулятор с обработкой исключений
# Исключения: 
#   - ValueError: неверный формат числа
#   - ZeroDivisionError: деление на ноль

def calculator():
    print("Калькулятор")
    print("Поддерживаемые операции: +, -, *, /")
    
    try:
        # Ввод данных
        num1 = float(input("Введите первое число: "))
        operator = input("Введите оператор (+, -, *, /): ")
        num2 = float(input("Введите второе число: "))
        
        # Выполнение операции
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                raise ZeroDivisionError("Деление на ноль невозможно!")
            result = num1 / num2
        else:
            print(" Неверный оператор!")
            return
        
        # Вывод результата
        print(f"Результат: {num1} {operator} {num2} = {result}")
        
    except ValueError:
        print("Ошибка: Введено не число!")
    except ZeroDivisionError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Неизвестная ошибка: {e}")

# Запуск калькулятора
if __name__ == "__main__":
    calculator()