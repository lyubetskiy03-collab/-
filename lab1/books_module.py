# -*- coding: utf-8 -*-

class Book:
    """Класс для представления книги"""
    
    def __init__(self, title, author, price, edition, pages):
        """
        Конструктор класса Book
        
        Args:
            title (str): Название книги
            author (str): Автор книги
            price (float): Цена книги
            edition (int): Номер издания
            pages (int): Количество страниц
        """
        self.title = title
        self.author = author
        self.price = price
        self.edition = edition
        self.pages = pages
    
    def __str__(self):
        """Строковое представление книги"""
        return f"{self.title:20} | {self.author:20} | ${self.price:8.2f} | Изд.{self.edition:2d} | {self.pages:4d} стр."
    
    def to_file_string(self):
        """Представление для записи в файл"""
        return f"{self.title:20} | {self.author:20} | ${self.price:8.2f} | Изд.{self.edition:2d} | {self.pages:4d} стр."
    
    def __repr__(self):
        """Представление для отладки"""
        return f"Book('{self.title}', '{self.author}', {self.price}, {self.edition}, {self.pages})"


def create_book_array():
    """Создание массива из 12 книг"""
    books = [
        Book("Война и мир", "Лев Толстой", 1200.50, 10, 1300),
        Book("Преступление и наказание", "Федор Достоевский", 850.0, 5, 672),
        Book("1984", "Джордж Оруэлл", 650.0, 3, 328),
        Book("Гарри Поттер", "Дж.К. Роулинг", 1500.0, 1, 500),
        Book("Маленький принц", "Антуан де Сент-Экзюпери", 450.0, 15, 96),
        Book("Анна Каренина", "Лев Толстой", 950.0, 7, 864),
        Book("Мастер и Маргарита", "Михаил Булгаков", 750.0, 8, 480),
        Book("Скотный двор", "Джордж Оруэлл", 500.0, 2, 112),
        Book("Гордость и предубеждение", "Джейн Остин", 680.0, 9, 432),
        Book("Убить пересмешника", "Харпер Ли", 720.0, 12, 376),
        Book("Властелин колец", "Дж.Р.Р. Толкин", 1800.0, 3, 1178),
        Book("Шерлок Холмс", "Артур Конан Дойл", 900.0, 11, 307)
    ]
    return books


def sort_by_price_descending(books):
    """Сортировка по цене (по убыванию)"""
    return sorted(books, key=lambda x: x.price, reverse=True)


def sort_by_author_ascending(books):
    """Сортировка по автору (по возрастанию)"""
    return sorted(books, key=lambda x: x.author.lower())


def sort_by_pages_ascending(books):
    """Сортировка по страницам (по возрастанию)"""
    return sorted(books, key=lambda x: x.pages)


def save_to_file(books, filename):
    """Сохранение массива в файл"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("=" * 60 + "\n")
            file.write("СОХРАНЕННЫЙ МАССИВ КНИГ\n")
            file.write("=" * 60 + "\n")
            file.write("Название              | Автор                | Цена      | Изд. | Страниц\n")
            file.write("-" * 60 + "\n")
            
            for book in books:
                file.write(book.to_file_string() + "\n")
            
            file.write("=" * 60 + "\n")
            file.write(f"Всего книг: {len(books)}\n")
        
        return True, f"Файл успешно сохранен: {filename}"
    except Exception as e:
        return False, f"Ошибка при сохранении: {str(e)}"


def display_books(books, title="СПИСОК КНИГ"):
    """Отображение массива книг"""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)
    print("Название              | Автор                | Цена      | Изд. | Страниц")
    print("-" * 60)
    
    for book in books:
        print(book)
    
    print("=" * 60)
    print(f"Всего книг: {len(books)}")