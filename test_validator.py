import pytest
from validator import validate_iin, validate_bin


def test_valid_iin():
    # Корректный ИИН (проверяем успешный сценарий)
    assert validate_iin("870905300008") == True


def test_invalid_iin_length():
    # Неверная длина
    assert validate_iin("1234567890") == False


def test_invalid_iin_non_digits():
    # Недопустимые символы
    assert validate_iin("87A905350123") == False


def test_invalid_iin_date():
    # Некорректная дата рождения
    assert validate_iin("991332350123") == False


def test_valid_bin():
    # Корректный БИН
    assert validate_bin("180540003235") == True


def test_invalid_bin_start():
    # БИН не может начинаться с 00
    assert validate_bin("001234567890") == False


def test_invalid_bin_length():
    # БИН неверной длины
    assert validate_bin("12345678901") == False


def test_invalid_bin_chars():
    # БИН с буквами
    assert validate_bin("18A540003235") == False
