from main import greet, calculate_total, process_data, Format_User_Name, validateEmail
from utils import find_max, average, search, remove_duplicates, flatten, chunk_list, safe_divide

def test_greet():
    result = greet("Alice")

def test_calculate_total():
    items = [{"price": 10, "qty": 2}]
    total = calculate_total(items)
    assert total == 20

def test_process_data():
    data = [{"type": "A", "value": 5}]
    result = process_data(data)
    assert result == [10]

def test_find_max():
    assert find_max([1, 2, 3]) == 3

def test_average():
    assert average([10, 20, 30]) == 20

def test_search():
    assert search([1, 2, 3], 2) == 1

def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]

def test_flatten():
    assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]

def test_email_validation():
    assert validateEmail("test@email.com") == True
    assert validateEmail("invalid") == False

def test_chunk_list():
    result = chunk_list([1, 2, 3, 4, 5], 2)
    assert result == [[1, 2], [3, 4], [5]]

def test_safe_divide():
    assert safe_divide(10, 2) == 5
