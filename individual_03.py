def remove_spaces(text):
    return text.replace(" ", "")


if __name__ == "__main__":
    text = input("Введите строку: ")
    print(f"Результат: {remove_spaces(text)!r}")
