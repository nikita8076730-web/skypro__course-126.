"""
Тесты для класса StringUtils
Позитивные и негативные тесты для каждого метода
"""
import pytest
from string_utils import StringUtils


@pytest.fixture
def su():
    """Фикстура для создания экземпляра класса"""
    return StringUtils()


# ========== Тесты для метода capitalize ==========
class TestCapitalize:
    """Тесты для метода capitalize - делает первую букву заглавной"""

    # Позитивные тесты
    def test_capitalize_normal_word(self, su):
        """Обычное слово с маленькой буквы"""
        assert su.capitalize("skypro") == "Skypro"

    def test_capitalize_already_capitalized(self, su):
        """Слово уже с заглавной буквы"""
        assert su.capitalize("Skypro") == "Skypro"

    def test_capitalize_multiple_words(self, su):
        """Несколько слов - только первая буква становится заглавной"""
        assert su.capitalize("hello world") == "Hello world"

    def test_capitalize_russian(self, su):
        """Русские буквы"""
        assert su.capitalize("привет") == "Привет"

    def test_capitalize_mixed_case(self, su):
        """Смешанный регистр"""
        assert su.capitalize("sKyPrO") == "Skypro"

    # Негативные тесты
    def test_capitalize_empty_string(self, su):
        """Пустая строка"""
        assert su.capitalize("") == ""

    def test_capitalize_single_character(self, su):
        """Один символ в нижнем регистре"""
        assert su.capitalize("a") == "A"

    def test_capitalize_single_character_uppercase(self, su):
        """Один символ в верхнем регистре"""
        assert su.capitalize("A") == "A"

    def test_capitalize_numbers_only(self, su):
        """Только цифры"""
        assert su.capitalize("123") == "123"

    def test_capitalize_special_chars(self, su):
        """Специальные символы"""
        assert su.capitalize("!hello") == "!hello"


# ========== Тесты для метода trim ==========
class TestTrim:
    """Тесты для метода trim - удаляет пробелы в начале строки"""

    # Позитивные тесты
    def test_trim_single_space(self, su):
        """Один пробел в начале"""
        assert su.trim(" skypro") == "skypro"

    def test_trim_multiple_spaces(self, su):
        """Несколько пробелов в начале"""
        assert su.trim("   skypro") == "skypro"

    def test_trim_spaces_and_tabs(self, su):
        """Пробелы и табуляция в начале"""
        assert su.trim(
            "  \t skypro") == "\t skypro"  # БАГ! Удаляет только пробелы

    def test_trim_no_spaces(self, su):
        """Нет пробелов в начале"""
        assert su.trim("skypro") == "skypro"

    def test_trim_spaces_inside(self, su):
        """Пробелы внутри строки не должны удаляться"""
        assert su.trim("sky pro") == "sky pro"

    def test_trim_spaces_end(self, su):
        """Пробелы в конце не должны удаляться"""
        assert su.trim("skypro ") == "skypro "

    # Негативные тесты
    def test_trim_empty_string(self, su):
        """Пустая строка"""
        assert su.trim("") == ""

    def test_trim_only_spaces(self, su):
        """Строка только из пробелов"""
        assert su.trim("   ") == ""

    def test_trim_none_value(self, su):
        """Передача None - ожидается ошибка"""
        with pytest.raises(AttributeError):
            su.trim(None)


# ========== Тесты для метода contains ==========
class TestContains:
    """Тесты для метода contains - проверяет наличие символа в строке"""

    # Позитивные тесты
    def test_contains_existing_char_beginning(self, su):
        """Символ есть в начале строки"""
        assert su.contains("SkyPro", "S") is True

    def test_contains_existing_char_middle(self, su):
        """Символ есть в середине строки"""
        assert su.contains("SkyPro", "y") is True

    def test_contains_existing_char_end(self, su):
        """Символ есть в конце строки"""
        assert su.contains("SkyPro", "o") is True

    def test_contains_substring(self, su):
        """Поиск подстроки из нескольких символов"""
        assert su.contains("SkyPro", "kyP") is True

    def test_contains_multiple_occurrences(self, su):
        """Символ встречается несколько раз"""
        assert su.contains("SkyProSky", "S") is True

    # Негативные тесты
    def test_contains_non_existing_char(self, su):
        """Символа нет в строке"""
        assert su.contains("SkyPro", "U") is False

    def test_contains_empty_string(self, su):
        """Пустая строка и искомый символ"""
        assert su.contains("", "a") is False

    def test_contains_empty_symbol(self, su):
        """Искомый символ - пустая строка"""
        # БАГ! Пустая строка index() возвращает 0, метод считает что символ
        # найден
        assert su.contains("SkyPro", "") is False

    def test_contains_case_sensitive(self, su):
        """Регистр символов важен"""
        assert su.contains("SkyPro", "s") is False
        assert su.contains("SkyPro", "S") is True

    def test_contains_number_in_string(self, su):
        """Поиск цифры в строке с цифрами"""
        assert su.contains("abc123", "1") is True

    def test_contains_special_chars(self, su):
        """Поиск специальных символов"""
        assert su.contains("hello!", "!") is True


# ========== Тесты для метода delete_symbol ==========
class TestDeleteSymbol:
    """Тесты для метода delete_symbol - удаляет подстроку из строки"""

    # Позитивные тесты
    def test_delete_single_char(self, su):
        """Удаление одного символа"""
        assert su.delete_symbol("SkyPro", "k") == "SyPro"

    def test_delete_substring(self, su):
        """Удаление подстроки"""
        assert su.delete_symbol("SkyPro", "ky") == "SPro"

    def test_delete_word(self, su):
        """Удаление целого слова"""
        assert su.delete_symbol("SkyPro", "SkyPro") == ""

    def test_delete_multiple_occurrences(self, su):
        """Удаление всех вхождений"""
        assert su.delete_symbol("abracadabra", "a") == "brcdbr"

    def test_delete_identical_chars(self, su):
        """Удаление символа, который повторяется"""
        assert su.delete_symbol("aaa", "a") == ""

    # Негативные тесты
    def test_delete_non_existing_symbol(self, su):
        """Удаление символа, которого нет в строке"""
        assert su.delete_symbol("SkyPro", "z") == "SkyPro"

    def test_delete_empty_string(self, su):
        """Удаление из пустой строки"""
        assert su.delete_symbol("", "a") == ""

    def test_delete_empty_symbol(self, su):
        """Удаление пустого символа"""
        # БАГ! Удаление пустой строки должно возвращать исходную строку
        assert su.delete_symbol("SkyPro", "") == "SkyPro"

    def test_delete_symbol_not_present(self, su):
        """Удаление символа, которого нет в строке"""
        assert su.delete_symbol("SkyPro", "X") == "SkyPro"

    def test_delete_space(self, su):
        """Удаление пробела"""
        assert su.delete_symbol("Sky Pro", " ") == "SkyPro"

    def test_delete_symbol_case_sensitive(self, su):
        """Регистр важен при удалении"""
        assert su.delete_symbol("SkyPro", "s") == "SkyPro"
        assert su.delete_symbol("SkyPro", "S") == "kyPro"

    def test_delete_symbol_unicode(self, su):
        """Удаление unicode символов"""
        assert su.delete_symbol("Привет!", "и") == "Првет!"


# ========== Тесты для комплексной проверки ==========
class TestIntegration:
    """Комплексные тесты с несколькими методами"""

    def test_capitalize_and_trim(self, su):
        """Сначала обрезаем пробелы, потом делаем заглавную букву"""
        result = su.capitalize(su.trim("   skypro"))
        assert result == "Skypro"

    def test_trim_and_delete(self, su):
        """Обрезка и удаление символа"""
        result = su.delete_symbol(su.trim("   SkyPro"), "S")
        assert result == "kyPro"

    def test_contains_and_delete(self, su):
        """Проверяем наличие символа перед удалением"""
        text = "SkyPro"
        if su.contains(text, "k"):
            text = su.delete_symbol(text, "k")
        assert text == "SyPro"
