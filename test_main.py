import pytest
from main import greet, calculate_total, process_data, format_user_name, validate_email
from utils import (
    find_max,
    find_min,
    average,
    search,
    remove_duplicates,
    flatten,
    chunk_list,
    safe_divide,
    is_palindrome,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    merge_dicts,
)


def test_greet():
    result = greet("Alice")
    assert result == "hello, Alice! welcome to the app"


def test_calculate_total():
    items = [{"price": 10, "qty": 2}]
    total = calculate_total(items)
    assert total == 21.6


def test_calculate_total_multiple_items():
    items = [{"price": 10, "qty": 2}, {"price": 5, "qty": 3}]
    total = calculate_total(items)
    assert total == pytest.approx(37.8)


def test_process_data():
    data = [{"type": "A", "value": 5}]
    result = process_data(data)
    assert result == [10]


def test_process_data_all_types():
    data = [{"type": "A", "value": 1}, {"type": "B", "value": 1}, {"type": "C", "value": 1}]
    assert process_data(data) == [2, 3, 4]


def test_process_data_unknown_type():
    data = [{"type": "Z", "value": 5}]
    assert process_data(data) == []


def test_format_user_name():
    assert format_user_name("John", "Doe") == "john.doe"


def test_validate_email_valid():
    assert validate_email("test@email.com") is True


def test_validate_email_invalid():
    assert validate_email("invalid") is False


def test_find_max():
    assert find_max([1, 2, 3]) == 3


def test_find_max_single():
    assert find_max([5]) == 5


def test_find_min():
    assert find_min([3, 1, 2]) == 1


def test_average():
    assert average([10, 20, 30]) == 20


def test_search_found():
    assert search([1, 2, 3], 2) == 1


def test_search_not_found():
    assert search([1, 2, 3], 99) == -1


def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]


def test_remove_duplicates_no_dupes():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


def test_flatten():
    assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]


def test_flatten_mixed():
    assert flatten([1, [2, 3], 4]) == [1, 2, 3, 4]


def test_chunk_list_exact():
    assert chunk_list([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_chunk_list_partial_last():
    result = chunk_list([1, 2, 3, 4, 5], 2)
    assert result == [[1, 2], [3, 4], [5]]


def test_safe_divide():
    assert safe_divide(10, 2) == 5


def test_safe_divide_by_zero():
    assert safe_divide(10, 0) is None


def test_is_palindrome_true():
    assert is_palindrome("racecar") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False


def test_is_palindrome_case_insensitive():
    assert is_palindrome("Racecar") is True


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212


def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100


def test_merge_dicts():
    result = merge_dicts({"a": 1}, {"b": 2})
    assert result == {"a": 1, "b": 2}


def test_merge_dicts_overlap():
    result = merge_dicts({"a": 1}, {"a": 2, "b": 3})
    assert result == {"a": 2, "b": 3}
