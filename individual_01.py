def frame_word(word):
    stars = "*" * len(word)
    return stars + word + stars


if __name__ == "__main__":
    word = input("Введите слово: ")
    print(f"Результат: {frame_word(word)}")
