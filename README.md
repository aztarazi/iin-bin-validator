# 🇰🇿 iin-bin-validator

Инструмент (утилита) для проверки корректности идентификационных номеров **ИИН** и **БИН** Казахстана.

---

##  Возможности
- Проверяет корректность длины и формата ИИН/БИН  
- Валидирует дату рождения для ИИН  
- Проверяет контрольную сумму  
- Имеет автоматические юнит-тесты (pytest)

---

##  Установка и запуск

```bash
# Клонировать репозиторий
git clone https://github.com/aztarazi/iin-bin-validator.git
cd iin-bin-validator

# Установить зависимости
pip install -r requirements.txt

# Запустить программу
python main.py

##  Пример работы
Введите ИИН или БИН: 870905350123  
Корректный ИИН
Введите ИИН или БИН: 001234567890  
Некорректный ИИН/БИН

## Тесты
pytest -v

## Результат выполнения тестов:
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2
collected 8 items

test_validator.py::test_valid_iin PASSED
test_validator.py::test_invalid_iin_length PASSED
test_validator.py::test_invalid_iin_non_digits PASSED
test_validator.py::test_invalid_iin_date PASSED
test_validator.py::test_valid_bin PASSED
test_validator.py::test_invalid_bin_start PASSED
test_validator.py::test_invalid_bin_length PASSED
test_validator.py::test_invalid_bin_chars PASSED

============================== 8 passed in 0.05s =============================
