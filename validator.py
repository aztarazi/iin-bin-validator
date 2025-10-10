from datetime import datetime


def validate_iin(iin: str) -> bool:
    if len(iin) != 12 or not iin.isdigit():
        return False

    # Проверка даты рождения
    try:
        yy = int(iin[0:2])
        mm = int(iin[2:4])
        dd = int(iin[4:6])
        century_code = int(iin[6])
        if century_code in [1, 2]:
            year = 1800 + yy
        elif century_code in [3, 4]:
            year = 1900 + yy
        elif century_code in [5, 6]:
            year = 2000 + yy
        else:
            return False
        datetime(year, mm, dd)
    except ValueError:
        return False

    # Контрольная сумма
    weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    total = sum(int(iin[i]) * weights[i] for i in range(11)) % 11
    if total == 10:
        weights = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2]
        total = sum(int(iin[i]) * weights[i] for i in range(11)) % 11
        if total == 10:
            return False

    return total == int(iin[11])


def validate_bin(bin_str: str) -> bool:
    if len(bin_str) != 12 or not bin_str.isdigit():
        return False
    if bin_str.startswith("00"):
        return False

    weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    total = sum(int(bin_str[i]) * weights[i] for i in range(11)) % 11
    if total == 10:
        weights = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2]
        total = sum(int(bin_str[i]) * weights[i] for i in range(11)) % 11
        if total == 10:
            return False

    return total == int(bin_str[11])
