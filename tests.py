import pytest
from main import BooksCollector

# фикстуры / fixtures

@pytest.fixture(scope='function')
def name():
    return '3 мушкетера'

@pytest.fixture(scope='function')
def name2():
    return 'Шерлок холмс / Scherlok Holmes'

@pytest.fixture(scope='function')
def name3():
    return 'Незнайка на луне'

@pytest.fixture(scope='function')
def name4():
    return 'Чарли Чаплин'

@pytest.fixture(scope='function')
def name5():
    return 'The killer'

@pytest.fixture(scope='function')
def five_names(name, name2, name3, name4, name5, request):
    return [name, name2, name3, name4, name5]

@pytest.fixture(scope='function')
def genre_fantastic():
    return 'Фантастика'

@pytest.fixture(scope='function')
def genre_detectives():
    return 'Детективы'

@pytest.fixture(scope='function')
def genre_cartoons():
    return 'Мультфильмы'

@pytest.fixture(scope='function')
def genre_comedy():
    return 'Комедии'

@pytest.fixture(scope='function')
def genre_horrors():
    return 'Ужасы'

@pytest.fixture(scope='function')
def all_genres(genre_fantastic, genre_detectives, genre_cartoons, genre_comedy, genre_horrors, request):
    return [genre_fantastic, genre_detectives, genre_cartoons, genre_comedy, genre_horrors]

@pytest.fixture(scope='function')
def books_collector():
    books_collector = BooksCollector()
    return books_collector

@pytest.fixture(scope='function')
def too_long_name():
    return 'Три мушкетераТри мушкетераТри мушкетераТри'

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

    def test_add_new_book_adds_book_with_valid_name(self, name, books_collector):
        books_collector.add_new_book(name)
        assert name in books_collector.books_genre and len(books_collector.books_genre) == 1

    # 1а добавляем 5 книг с различным корректным именем

    @pytest.mark.parametrize('parametrize_name', ['name', 'name2', 'name3', 'name4', 'name5'])
    def test_add_new_book_adds_5_books_with_valid_different_name(self, parametrize_name, books_collector):
        books_collector.add_new_book(parametrize_name)
        assert parametrize_name in books_collector.books_genre
        assert len(books_collector.books_genre) == 1

    # 2 - добавляем 1 книгу с НЕкорректным именем

    def test_add_new_book_not_adds_book_with_name_longer_than_40_symbols(self, too_long_name, books_collector):
        books_collector.add_new_book(too_long_name)
        assert too_long_name not in books_collector.books_genre
        assert len(books_collector.books_genre) == 0

    # 2a - добавляем одну и ту же книгу дважды

    def test_add_new_book_adds_two_book_with_same_name_no_duplicate(self, name, books_collector):
        books_collector.add_new_book(name)
        books_collector.add_new_book(name)
        assert name in books_collector.books_genre
        assert len(books_collector.books_genre) == 1

    # 3 - добавляем жанр одной книге

    def test_set_book_genre_assigns_genre_correctly(self, name, genre_fantastic, books_collector):
        books_collector.add_new_book(name)
        books_collector.set_book_genre(name, genre_fantastic)
        assert genre_fantastic in books_collector.books_genre.values()

    # 4 - получаем жанр книги по ее имени

    def test_get_book_genre_returns_correct_genre(self, name, genre_fantastic, books_collector):
        books_collector.add_new_book(name)
        books_collector.set_book_genre(name, genre_fantastic)
        assert books_collector.get_book_genre(name) == books_collector.books_genre[name]

    # 5 - выводим список книг с определённым жанром

    def test_get_books_with_specific_genre_returns_only_books_specific_genre(self, five_names, all_genres, books_collector):
        for book_name in five_names:
            books_collector.add_new_book(book_name)
        books_collector.set_book_genre(five_names[0], all_genres[0])
        books_collector.set_book_genre(five_names[1], all_genres[1])
        books_collector.set_book_genre(five_names[2], all_genres[2])
        books_collector.set_book_genre(five_names[3], all_genres[0])
        assert five_names[0] in books_collector.get_books_with_specific_genre(all_genres[0])
        assert five_names[3] in books_collector.get_books_with_specific_genre(all_genres[0])

        # 6 - получаем словарь books_genre

    @pytest.mark.parametrize(
        'parametrize_name, parametrize_genre',
        [
            ['name', 'genre_fantastic'],
            ['name2', 'genre_detectives'],
            ['name3', 'genre_cartoons']
        ]
    )
    def test_get_books_genre_returns_books_genre(self, parametrize_name, parametrize_genre, books_collector):
        books_collector.add_new_book(parametrize_name)
        books_collector.set_book_genre(parametrize_name, parametrize_genre)
        assert parametrize_name, parametrize_genre in books_collector.books_genre

    # 7 - возвращаем книги, подходящие детям

    def test_get_books_for_children_adds_books_in_list_filters_by_age_rating(self, five_names, all_genres, books_collector):
        i = 0
        for book_name in five_names:
            books_collector.add_new_book(book_name)
            books_collector.set_book_genre(book_name, all_genres[i])
            i += 1

        assert five_names == list(books_collector.books_genre.keys())
        assert all_genres == list(books_collector.books_genre.values())

        for book_name in books_collector.get_books_for_children():
            assert books_collector.books_genre[book_name] not in books_collector.genre_age_rating

    # 8 - добавляем книгу в Избранное

    @pytest.mark.parametrize('parametrize_name', [['name', 'name2', 'name3', 'name4']])
    def test_add_book_in_favorites_returns_list_favorites_books(self, parametrize_name, books_collector):
        for book_name in parametrize_name:
            books_collector.add_new_book(book_name)
        books_collector.add_book_in_favorites(parametrize_name[0])
        books_collector.add_book_in_favorites(parametrize_name[1])
        assert len(books_collector.favorites) == 2
        assert parametrize_name[0] in books_collector.favorites and parametrize_name[1] in books_collector.favorites

    # 9 - удаляем книгу из Избранного

    def test_delete_book_from_favorites_remove_book_from_favorites_books(self, name, books_collector):
        books_collector.add_new_book(name)
        books_collector.add_book_in_favorites(name)
        assert name in books_collector.favorites and len(books_collector.favorites) == 1
        books_collector.delete_book_from_favorites(name)
        assert name not in books_collector.favorites and len(books_collector.favorites) == 0

    # 10 - получаем список Избранных книг

    @pytest.mark.parametrize('parametrize_name',
                             [['3 мушкетера',
                               'Шерлок холмс / Scherlok Holmes',
                               'Незнайка на луне']])
    def test_get_list_of_favorites_books_returns_list_favorites_books(self, parametrize_name, books_collector):
        for book_name in parametrize_name:
            books_collector.add_new_book(book_name)
            books_collector.add_book_in_favorites(book_name)
        assert books_collector.get_list_of_favorites_books() == books_collector.favorites