# qa_python
# Тесты для BooksCollector

Простой набор тестов для проверки работы класса BooksCollector.

## Список тестов (9 штук)

1. **test_add_new_book** — проверяет добавление новой книги
2. **test_add_new_book_long_name** — проверяет, что длинное название (более 40 символов) не добавляется
3. **test_set_book_genre** — проверяет установку жанра для книги
4. **test_get_book_genre** — проверяет получение жанра книги
5. **test_get_books_with_specific_genre** — проверяет поиск книг по жанру
6. **test_get_books_for_children** — проверяет получение детских книг (без возрастного рейтинга)
7. **test_add_book_in_favorites** — проверяет добавление книги в избранное
8. **test_delete_book_from_favorites** — проверяет удаление книги из избранного
9. **test_get_list_of_favorites_books** — проверяет получение списка избранных книг

## Запуск

```bash
pytest -v tests.py
