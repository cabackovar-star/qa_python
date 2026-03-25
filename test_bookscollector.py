<<<<<<< HEAD
from main import BooksCollector
=======
import pytest


from books import BooksCollector
>>>>>>> 576c3493022d827c1378e4bbee75b9e19aa4feb3

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
<<<<<<< HEAD
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
=======
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
   
    # 1. Тест для add_new_book - добавление книги
    def test_add_new_book(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        assert "Книга" in collector.books_genre

    # 2. Тест для add_new_book - слишком длинное название
    def test_add_new_book_long_name(self):
        collector = BooksCollector()
        collector.add_new_book("А" * 41)  # 41 символ
        assert "А" * 41 not in collector.books_genre

    # 3. Тест для set_book_genre - установка жанра
    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.set_book_genre("Книга", "Фантастика")
        assert collector.books_genre["Книга"] == "Фантастика"

    # 4. Тест для get_book_genre - получение жанра
    def test_get_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.set_book_genre("Книга", "Комедии")
        assert collector.get_book_genre("Книга") == "Комедии"

    # 5. Тест для get_books_with_specific_genre - книги с жанром
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Детектив 1")
        collector.set_book_genre("Детектив 1", "Детективы")
        collector.add_new_book("Детектив 2")
        collector.set_book_genre("Детектив 2", "Детективы")
        
        books = collector.get_books_with_specific_genre("Детективы")
        assert books == ["Детектив 1", "Детектив 2"]

    # 6. Тест для get_books_for_children - детские книги
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book("Мультик")
        collector.set_book_genre("Мультик", "Мультфильмы")
        collector.add_new_book("Ужасы")
        collector.set_book_genre("Ужасы", "Ужасы")
        
        children_books = collector.get_books_for_children()
        assert "Мультик" in children_books
        assert "Ужасы" not in children_books

    # 7. Тест для add_book_in_favorites - добавление в избранное
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.add_book_in_favorites("Книга")
        assert "Книга" in collector.favorites

    # 8. Тест для delete_book_from_favorites - удаление из избранного
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.add_book_in_favorites("Книга")
        collector.delete_book_from_favorites("Книга")
        assert "Книга" not in collector.favorites

    # 9. Тест для get_list_of_favorites_books - список избранного
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book("Книга 1")
        collector.add_new_book("Книга 2")
        collector.add_book_in_favorites("Книга 1")
        collector.add_book_in_favorites("Книга 2")
        
        favorites = collector.get_list_of_favorites_books()
        assert favorites == ["Книга 1", "Книга 2"]
>>>>>>> 576c3493022d827c1378e4bbee75b9e19aa4feb3
