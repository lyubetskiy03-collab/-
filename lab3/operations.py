from abc import ABC, abstractmethod
import math

# Интерфейс (абстрактный класс) для операции
class IOperation(ABC):
    @abstractmethod
    def get_name(self) -> str:
        """Возвращает название операции"""
        pass
    
    @abstractmethod
    def get_sign(self) -> str:
        """Возвращает знак операции"""
        pass
    
    @abstractmethod
    def execute(self, a: int, b: int) -> int:
        """Выполняет операцию над двумя числами"""
        pass

# Класс для целочисленного деления (DIV)
class Division(IOperation):
    def get_name(self) -> str:
        return "Целочисленное деление"
    
    def get_sign(self) -> str:
        return "//"
    
    def execute(self, a: int, b: int) -> int:
        if b == 0:
            raise ValueError("Деление на ноль")
        return a // b

# Класс для остатка от деления (MOD)
class Modulo(IOperation):
    def get_name(self) -> str:
        return "Остаток от деления"
    
    def get_sign(self) -> str:
        return "%"
    
    def execute(self, a: int, b: int) -> int:
        if b == 0:
            raise ValueError("Деление на ноль")
        return a % b

# Класс для НОД (GCD)
class GCD(IOperation):
    def get_name(self) -> str:
        return "Наибольший общий делитель"
    
    def get_sign(self) -> str:
        return "НОД"
    
    def execute(self, a: int, b: int) -> int:
        return math.gcd(a, b)

# Класс для НОК (LCM)
class LCM(IOperation):
    def get_name(self) -> str:
        return "Наименьшее общее кратное"
    
    def get_sign(self) -> str:
        return "НОК"
    
    def execute(self, a: int, b: int) -> int:
        return abs(a * b) // math.gcd(a, b)

# Функция для безопасного ввода числа
def input_number(prompt: str) -> int:
    while True:
        try:
            value = input(prompt)
            return int(value)
        except ValueError:
            print("Ошибка! Пожалуйста, введите целое число.")

# Простой UI (консольный интерфейс)
def main():
    print("=" * 50)
    print("КАЛЬКУЛЯТОР ЦЕЛОЧИСЛЕННЫХ ОПЕРАЦИЙ")
    print("=" * 50)
    
    # Ввод чисел от пользователя
    print("\nВведите два целых числа:")
    a = input_number("Первое число (a): ")
    b = input_number("Второе число (b): ")
    
    # Создаем список операций
    operations = [
        Division(),
        Modulo(),
        GCD(),
        LCM()
    ]
    
    print("\n" + "=" * 50)
    print(f"РЕЗУЛЬТАТЫ ДЛЯ ЧИСЕЛ {a} И {b}:")
    print("=" * 50)
    
    # Выполняем все операции и выводим результаты
    for op in operations:
        try:
            result = op.execute(a, b)
            print(f"{op.get_name():<30} {a:>3} {op.get_sign():<4} {b:<3} = {result}")
        except ValueError as e:
            print(f"{op.get_name():<30} {a:>3} {op.get_sign():<4} {b:<3} = ОШИБКА: {e}")
    
    print("=" * 50)
    
    # Дополнительно: возможность проверить другую пару чисел
    while True:
        choice = input("\nХотите выполнить операции с другими числами? (да/нет): ").lower()
        if choice in ['да', 'д', 'yes', 'y']:
            print("\n" + "-" * 30)
            a = input_number("Первое число (a): ")
            b = input_number("Второе число (b): ")
            
            print(f"\nРезультаты для чисел {a} и {b}:")
            print("-" * 30)
            
            for op in operations:
                try:
                    result = op.execute(a, b)
                    print(f"{op.get_name():<30} {a:>3} {op.get_sign():<4} {b:<3} = {result}")
                except ValueError as e:
                    print(f"{op.get_name():<30} {a:>3} {op.get_sign():<4} {b:<3} = ОШИБКА: {e}")
        else:
            print("\nСпасибо за использование программы!")
            break

# Запуск программы
if __name__ == "__main__":
    main()