def common_prefix_length(first, second):
    limit = min(len(first), len(second))
    count = 0
    while count < limit and first[count] == second[count]:
        count += 1
    return count


if __name__ == "__main__":
    first = input("Введите первое слово: ")
    second = input("Введите второе слово: ")
    count = common_prefix_length(first, second)
    if first != second:
        print(f"Разные слова: {count}")
    else:
        print("Разные слова: условие не выполнено")
    print(f"Слова могут совпадать: {count}")
