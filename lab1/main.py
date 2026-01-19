# -*- coding: utf-8 -*-

import os
from books_module import (
    create_book_array,
    sort_by_price_descending,
    sort_by_author_ascending,
    sort_by_pages_ascending,
    save_to_file,
    display_books
)


def clear_screen():
    """Очистка экрана консоли"""
    os.system('cls' if os.name == 'nt' else 'clear')


def display_menu():
    """Отображение главного меню"""
    print("\n" + "╔" + "═" * 58 + "╗")
    print("║{:^58}║".format("СИСТЕМА УПРАВЛЕНИЯ БИБЛИОТЕКОЙ"))
    print("╠" + "═" * 58 + "╣")
    print("║ {:56} ║".format("1. Показать исходный массив книг"))
    print("║ {:56} ║".format("2. Отсортировать по цене (убывание)"))
    print("║ {:56} ║".format("3. Отсортировать по автору (возрастание)"))
    print("║ {:56} ║".format("4. Отсортировать по страницам (возрастание)"))
    print("║ {:56} ║".format("5. Сохранить текущий массив в файл"))
    print("║ {:56} ║".format("6. Экспорт в разные форматы"))
    print("║ {:56} ║".format("7. Поиск книг"))
    print("║ {:56} ║".format("0. Выход"))
    print("╚" + "═" * 58 + "╝")


def search_books(books):
    """Поиск книг по критериям"""
    print("\n" + "═" * 60)
    print("ПОИСК КНИГ")
    print("═" * 60)
    print("1. По автору")
    print("2. По цене (диапазон)")
    print("3. По количеству страниц")
    print("0. Назад")
    
    choice = input("\nВыберите тип поиска: ")
    
    if choice == '1':
        author = input("Введите автора (часть имени): ").lower()
        results = [b for b in books if author in b.author.lower()]
        if results:
            display_books(results, f"НАЙДЕНО ПО АВТОРУ: {author}")
        else:
            print(f"\nКниги автора '{author}' не найдены.")
    
    elif choice == '2':
        try:
            min_price = float(input("Минимальная цена: "))
            max_price = float(input("Максимальная цена: "))
            results = [b for b in books if min_price <= b.price <= max_price]
            if results:
                display_books(results, f"КНИГИ В ДИАПАЗОНЕ ЦЕН: ${min_price}-${max_price}")
            else:
                print(f"\nКниги в диапазоне ${min_price}-${max_price} не найдены.")
        except ValueError:
            print("Ошибка: введите числовые значения для цены.")
    
    elif choice == '3':
        try:
            min_pages = int(input("Минимальное количество страниц: "))
            results = [b for b in books if b.pages >= min_pages]
            if results:
                display_books(results, f"КНИГИ ОТ {min_pages} СТРАНИЦ")
            else:
                print(f"\nКниги от {min_pages} страниц не найдены.")
        except ValueError:
            print("Ошибка: введите целое число для страниц.")
    
    input("\nНажмите Enter для продолжения...")


def export_to_formats(books):
    """Экспорт в разные форматы"""
    print("\n" + "═" * 60)
    print("ЭКСПОРТ В РАЗНЫЕ ФОРМАТЫ")
    print("═" * 60)
    print("1. CSV (через запятую)")
    print("2. TSV (через табуляцию)")
    print("3. JSON")
    print("4. Простой текст")
    print("0. Назад")
    
    choice = input("\nВыберите формат: ")
    filename = input("Введите имя файла (без расширения): ")
    
    if choice == '1':
        filename += '.csv'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("Название,Автор,Цена,Издание,Страницы\n")
            for book in books:
                f.write(f'"{book.title}","{book.author}",{book.price},{book.edition},{book.pages}\n')
        print(f"✓ Данные сохранены в CSV: {filename}")
    
    elif choice == '2':
        filename += '.tsv'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("Название\tАвтор\tЦена\tИздание\tСтраницы\n")
            for book in books:
                f.write(f"{book.title}\t{book.author}\t{book.price}\t{book.edition}\t{book.pages}\n")
        print(f"✓ Данные сохранены в TSV: {filename}")
    
    elif choice == '3':
        filename += '.json'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('[\n')
            for i, book in enumerate(books):
                f.write('  {\n')
                f.write(f'    "title": "{book.title}",\n')
                f.write(f'    "author": "{book.author}",\n')
                f.write(f'    "price": {book.price},\n')
                f.write(f'    "edition": {book.edition},\n')
                f.write(f'    "pages": {book.pages}\n')
                f.write('  }' + (',' if i < len(books)-1 else '') + '\n')
            f.write(']\n')
        print(f"✓ Данные сохранены в JSON: {filename}")
    
    elif choice == '4':
        filename += '.txt'
        success, message = save_to_file(books, filename)
        print(f"✓ {message}")
    
    input("\nНажмите Enter для продолжения...")


def main():
    """Главная функция программы"""
    # Создаем исходный массив книг
    books = create_book_array()
    current_books = books.copy()  # Копия для работы
    
    clear_screen()
    print("=" * 60)
    print("ПРАКТИЧЕСКОЕ ЗАДАНИЕ: МАССИВ ОБЪЕКТОВ BOOK")
    print("=" * 60)
    print("\nЗагружено книг:", len(books))
    print("Для навигации используйте цифры меню")
    
    while True:
        display_menu()
        choice = input("\nВведите номер действия: ")
        
        if choice == '1':
            clear_screen()
            display_books(current_books, "ИСХОДНЫЙ МАССИВ КНИГ")
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '2':
            clear_screen()
            current_books = sort_by_price_descending(current_books)
            display_books(current_books, "СОРТИРОВКА ПО ЦЕНЕ (УБЫВАНИЕ)")
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '3':
            clear_screen()
            current_books = sort_by_author_ascending(current_books)
            display_books(current_books, "СОРТИРОВКА ПО АВТОРУ (ВОЗРАСТАНИЕ)")
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '4':
            clear_screen()
            current_books = sort_by_pages_ascending(current_books)
            display_books(current_books, "СОРТИРОВКА ПО СТРАНИЦАМ (ВОЗРАСТАНИЕ)")
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '5':
            clear_screen()
            filename = input("Введите имя файла для сохранения (например: книги.txt): ")
            if not filename:
                filename = "books_output.txt"
            success, message = save_to_file(current_books, filename)
            print(f"\n{message}")
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '6':
            clear_screen()
            export_to_formats(current_books)
        
        elif choice == '7':
            clear_screen()
            search_books(current_books)
        
        elif choice == '0':
            print("\n" + "=" * 60)
            print("Спасибо за использование программы!")
            print("Созданные файлы находятся в папке проекта.")
            print("=" * 60)
            break
        
        else:
            print("\n Неверный выбор. Попробуйте снова.")
            input("Нажмите Enter для продолжения...")
        
        clear_screen()


if __name__ == "__main__":
    main()