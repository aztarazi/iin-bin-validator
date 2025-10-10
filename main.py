from validator import validate_iin, validate_bin


def main() -> None:
    number = input("Введите ИИН или БИН: ").strip()

    if validate_iin(number):
        print("Введён корректный ИИН.")
    elif validate_bin(number):
        print("Введён корректный БИН.")
    else:
        print("Некорректный номер. Проверьте введённые данные.")


if __name__ == "__main__":
    main()
