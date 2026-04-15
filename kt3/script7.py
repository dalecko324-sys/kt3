import csv


# Задание 1: Функция для парсинга CSV файла
def get_books(filename):
    """
    Парсит CSV файл и возвращает список списков с данными о книгах.

    Args:
        filename (str): путь к CSV файлу

    Returns:
        list: список списков вида [isbn, title, author, quantity, price]
    """
    books = []

    with open(filename, 'r', encoding='utf-8') as file:
        # Используем | как разделитель
        reader = csv.reader(file, delimiter='|')

        for row in reader:
            # Пропускаем пустые строки
            if not row or len(row) == 0:
                continue

            # Пропускаем строки с заголовками
            if row[0] == 'isbn':
                continue

            # Проверяем, что строка содержит 5 столбцов
            if len(row) == 5:
                isbn = row[0]
                title = row[1]
                author = row[2]
                quantity = int(row[3])
                price = float(row[4])

                books.append([isbn, title, author, quantity, price])

    return books


# Задание 2: Функция для фильтрации книг по подстроке в названии
def filtered_books(books, search_string):
    """
    Фильтрует книги по наличию подстроки в названии.
    Объединяет title и author в один элемент.

    Args:
        books (list): список книг от get_books()
        search_string (str): строка для поиска в названии

    Returns:
        list: список списков вида [isbn, 'title, author', quantity, price]
    """
    result = []
    search_lower = search_string.lower()

    for book in books:
        # book = [isbn, title, author, quantity, price]
        isbn, title, author, quantity, price = book

        # Проверяем, содержит ли название искомую подстроку (регистронезависимо)
        if search_lower in title.lower():
            # Объединяем title и author через запятую и пробел
            combined_title_author = f"{title}, {author}"
            result.append([isbn, combined_title_author, quantity, price])

    return result


# Задание 3: Функция для расчета общей стоимости
def calculate_total_cost(filtered_books):
    """
    Рассчитывает общую стоимость каждой книги (quantity * price).

    Args:
        filtered_books (list): результат функции filtered_books()

    Returns:
        list: список кортежей вида (isbn, quantity * price)
    """
    result = []

    for book in filtered_books:
        # book = [isbn, title_author, quantity, price]
        isbn = book[0]
        quantity = book[2]
        price = book[3]
        total_cost = quantity * price

        result.append((isbn, total_cost))

    return result


# Альтернативная версия filtered_books с необязательным параметром для чувствительности к регистру
def filtered_books_advanced(books, search_string, case_sensitive=False):
    """
    Расширенная версия фильтрации с возможностью выбора чувствительности к регистру.
    """
    result = []

    for book in books:
        isbn, title, author, quantity, price = book

        if case_sensitive:
            found = search_string in title
        else:
            found = search_string.lower() in title.lower()

        if found:
            combined_title_author = f"{title}, {author}"
            result.append([isbn, combined_title_author, quantity, price])

    return result


# Пример использования
if __name__ == "__main__":
    # Задание 1: Получаем все книги
    books = get_books("books.csv")
    print("Задание 1 - Все книги:")
    print(books)
    print(f"Всего книг: {len(books)}")
    print("\n" + "=" * 50 + "\n")

    # Задание 2: Фильтруем книги с "python" в названии
    filtered = filtered_books(books, "python")
    print("Задание 2 - Книги с 'python' в названии:")
    for book in filtered:
        print(book)
    print(f"\nНайдено книг: {len(filtered)}")
    print("\n" + "=" * 50 + "\n")

    # Задание 3: Рассчитываем общую стоимость
    total_costs = calculate_total_cost(filtered)
    print("Задание 3 - Общая стоимость (isbn, quantity*price):")
    for cost in total_costs:
        print(cost)