"""CSC 1001 - Programming Assignment 1.

Student starter file. Implement the eight required functions below.
The provided data types live in data.py; do not edit data.py.

For EVERY function, replace the TODO documentation with a short comment
explaining its purpose, input(s), and output. You may write helper functions.
"""

import data


# Part 1: vowel_count
def vowel_count(text: str) -> int:
    # Purpose: Count uppercase and lowercase vowels.
    # Input: A string of text.
    # Output: The number of a, e, i, o, and u characters.
    count = 0
    for letter in text:
        if letter in "aeiouAEIOU":
            count += 1
    return count


# Part 2: short_lists
def short_lists(items: list[list[int]]) -> list[list[int]]:
    # Purpose: Select nested lists with exactly two elements.
    # Input: A list of integer lists.
    # Output: A new list of pairs in their original order.
    result = []
    for item in items:
        if len(item) == 2:
            result.append(item)
    return result


# Part 3: ascending_pairs
def ascending_pairs(items: list[list[int]]) -> list[list[int]]:
    # Purpose: Put each pair in non-descending order.
    # Input: A list of integer lists.
    # Output: A new list with ordered pairs and other lists unchanged.
    result = []
    for item in items:
        if len(item) == 2 and item[0] > item[1]:
            result.append([item[1], item[0]])
        else:
            result.append(item)
    return result


# Part 4: add_prices
def add_prices(first: data.Price, second: data.Price) -> data.Price:
    # Purpose: Add two prices and carry excess cents into dollars.
    # Input: Two Price objects.
    # Output: A new Price with fewer than 100 cents.
    cents = first.cents + second.cents
    dollars = first.dollars + second.dollars + cents // 100
    return data.Price(dollars, cents % 100)


# Part 5: rectangle_area
def rectangle_area(rectangle: data.Rectangle) -> float:
    # Purpose: Calculate the area of an axis-aligned rectangle.
    # Input: A Rectangle with top-left and bottom-right corners.
    # Output: The area as a float.
    width = rectangle.bottom_right.x - rectangle.top_left.x
    height = rectangle.top_left.y - rectangle.bottom_right.y
    return float(width * height)


# Part 6: books_by_author
def books_by_author(author: str, books: list[data.Book]) -> list[data.Book]:
    # Purpose: Find books written by a particular author.
    # Input: An author name and a list of Book objects.
    # Output: A list of matching books in their original order.
    result = []
    for book in books:
        if author in book.authors:
            result.append(book)
    return result


# Part 7: circle_bound
def circle_bound(rectangle: data.Rectangle) -> data.Circle:
    # Purpose: Find the smallest circle enclosing a rectangle.
    # Input: A Rectangle with top-left and bottom-right corners.
    # Output: A new Circle centered at the rectangle's midpoint.
    x = (rectangle.top_left.x + rectangle.bottom_right.x) / 2
    y = (rectangle.top_left.y + rectangle.bottom_right.y) / 2
    dx = rectangle.top_left.x - x
    dy = rectangle.top_left.y - y
    radius = (dx ** 2 + dy ** 2) ** 0.5
    return data.Circle(data.Point(x, y), radius)


# Part 8: below_pay_average
def below_pay_average(employees: list[data.Employee]) -> list[str]:
    # Purpose: Find employees earning less than the average pay rate.
    # Input: A list of Employee objects.
    # Output: Their names, or an empty list if there are no employees.
    if len(employees) == 0:
        return []
    total = 0
    for employee in employees:
        total += employee.pay_rate
    average = total / len(employees)
    names = []
    for employee in employees:
        if employee.pay_rate < average:
            names.append(employee.name)
    return names
