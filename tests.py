import pytest
from main import BooksCollector
from data import (
    NAME, 
    NAME2, 
    NAME3, 
    NAME4, 
    NAME5,
    FIVE_NAMES,
    GENRE_FANTASTIC,
    GENRE_DETECTIVES,
    GENRE_CARTOONS,
    GENRE_COMEDY,
    GENRE_HORRORS,
    ALL_GENRES,
    TOO_LONG_NAME,
    TOO_LONG_NAME2,
    TOO_LONG_NAME3,
    NAME_39_CHARS,
    NAME_40_CHARS)

# фикстуры / fixtures

@pytest.fixture(scope='function')
def books_collector():
    books_collector = BooksCollector()
    return books_collector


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
        assert len(collector.get_books_genre()) == 2 #genre вместо rating 

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    

    # code

    # 1 - добавляем одну книгу с корректным именем

    def test_add_new_book_adds_book_with_valid_name(self, books_collector):
        books_collector.add_new_book(NAME)
        assert NAME in books_collector.books_genre and len(books_collector.books_genre) == 1
        for book_name in books_collector.books_genre:
            assert len(book_name) <= 40

    # 1а добавляем 5 книг с различным корректным именем (в т.ч. содержащим цифры, спецсимволы; англ., рус. буквы; написанные только строчными или прописными буквами)

    @pytest.mark.parametrize('parametrize_name', [NAME, NAME2, NAME3, NAME4, NAME5])
    def test_add_new_book_adds_5_books_with_valid_different_name(self, parametrize_name, books_collector):
        books_collector.add_new_book(parametrize_name)
        assert parametrize_name in books_collector.books_genre
        assert len(books_collector.books_genre) == 1
    
    # 1б добавление книги валидным с числом символов (больше 0 и меньше 41)
    @pytest.mark.parametrize('parametrize_name', ['a', 'аа', NAME, NAME_39_CHARS, NAME_40_CHARS])
    def test_add_new_book_add_books_len_name_more_0_and_less_41_symbols(self, parametrize_name, books_collector):
        books_collector.add_new_book(parametrize_name)
        assert parametrize_name in books_collector.books_genre
        assert len(books_collector.books_genre) == 1

    # 1в пробуем добавить книгу с пустым именем (0 символов)
    def test_add_new_book_not_adds_books_len_name_0_symbols(self, books_collector):
        books_collector.add_new_book('')
        assert '' not in books_collector.books_genre
        assert len(books_collector.books_genre) == 0


    # 2 - пробуем добавить книгу со слишком длинным именем (41, 42, 50 символов)
    @pytest.mark.parametrize('parametrize_name', [TOO_LONG_NAME, TOO_LONG_NAME2, TOO_LONG_NAME3])
    def test_add_new_book_not_adds_book_with_name_longer_than_40_symbols(self, parametrize_name, books_collector):
        books_collector.add_new_book(parametrize_name)
        assert parametrize_name not in books_collector.books_genre
        assert len(books_collector.books_genre) == 0

    # 2a - пробуем добавить одну и ту же книгу дважды

    def test_add_new_book_adds_two_book_with_same_name_no_duplicate(self, books_collector):
        books_collector.add_new_book(NAME)
        books_collector.add_new_book(NAME)
        assert NAME in books_collector.books_genre
        assert len(books_collector.books_genre) == 1

    # 3 - добавляем жанр одной книге

    def test_set_book_genre_assigns_genre_correctly(self, books_collector):
        books_collector.add_new_book(NAME)
        books_collector.set_book_genre(NAME, GENRE_FANTASTIC)
        assert GENRE_FANTASTIC in books_collector.books_genre.values()

    # 4 - получаем жанр книги по ее имени

    def test_get_book_genre_returns_correct_genre(self, books_collector):
        books_collector.add_new_book(NAME)
        books_collector.set_book_genre(NAME, GENRE_FANTASTIC)
        assert books_collector.get_book_genre(NAME) == books_collector.books_genre[NAME]

    # 5 - выводим список книг с определённым жанром

    def test_get_books_with_specific_genre_returns_only_books_specific_genre(self, books_collector):
        for book_name in FIVE_NAMES:
            books_collector.add_new_book(book_name)
        books_collector.set_book_genre(FIVE_NAMES[0], ALL_GENRES[0])
        books_collector.set_book_genre(FIVE_NAMES[1], ALL_GENRES[1])
        books_collector.set_book_genre(FIVE_NAMES[2], ALL_GENRES[2])
        books_collector.set_book_genre(FIVE_NAMES[3], ALL_GENRES[0])
        assert FIVE_NAMES[0] in books_collector.get_books_with_specific_genre(ALL_GENRES[0])
        assert FIVE_NAMES[3] in books_collector.get_books_with_specific_genre(ALL_GENRES[0])

        # 6 - получаем словарь books_genre

    @pytest.mark.parametrize(
        'parametrize_name, parametrize_genre',
        [
            [NAME, GENRE_FANTASTIC], 
            [NAME2, GENRE_DETECTIVES], 
            [NAME3, GENRE_CARTOONS]
        ]
    )
    def test_get_books_genre_returns_books_genre(self, parametrize_name, parametrize_genre, books_collector):
        books_collector.add_new_book(parametrize_name)
        books_collector.set_book_genre(parametrize_name, parametrize_genre)
        assert parametrize_name, parametrize_genre in books_collector.books_genre

    # 7 - возвращаем книги, подходящие детям

    def test_get_books_for_children_adds_books_in_list_filters_by_age_rating(self, books_collector):
        i = 0
        for book_name in FIVE_NAMES:
            books_collector.add_new_book(book_name)
            books_collector.set_book_genre(book_name, ALL_GENRES[i])
            i += 1

        assert FIVE_NAMES == list(books_collector.books_genre.keys())
        assert ALL_GENRES == list(books_collector.books_genre.values())

        for book_name in books_collector.get_books_for_children():
            assert books_collector.books_genre[book_name] not in books_collector.genre_age_rating

    # 8 - добавляем книгу в Избранное

    def test_add_book_in_favorites_returns_list_favorites_books(self, books_collector):
        books_collector.add_new_book(NAME)
        books_collector.add_book_in_favorites(NAME)
        assert len(books_collector.favorites) == 1
        assert NAME in books_collector.favorites

    # 8a пробуем добавить в избранное книгу, не находящуюся в коллекции
    def test_add_book_in_favorites_not_adds_book_not_in_collection(self, books_collector):
        books_collector.add_book_in_favorites(NAME)
        assert NAME not in books_collector.get_list_of_favorites_books()
        assert len(books_collector.get_list_of_favorites_books()) == 0

    # 9 - удаляем книгу из Избранного

    def test_delete_book_from_favorites_remove_book_from_favorites_books(self, books_collector):
        books_collector.add_new_book(NAME)
        books_collector.add_book_in_favorites(NAME)
        assert NAME in books_collector.favorites and len(books_collector.favorites) == 1
        books_collector.delete_book_from_favorites(NAME)
        assert NAME not in books_collector.favorites and len(books_collector.favorites) == 0

    # 10 - получаем список Избранных книг

    @pytest.mark.parametrize('parametrize_name', [[NAME, NAME2, NAME3]])
    def test_get_list_of_favorites_books_returns_list_favorites_books(self, parametrize_name, books_collector):
        for book_name in parametrize_name:
            books_collector.add_new_book(book_name)
            books_collector.add_book_in_favorites(book_name)
        assert books_collector.get_list_of_favorites_books() == books_collector.favorites