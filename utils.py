def find_max(numbers):
    max_val = numbers[0]
    for i in range(1, len(numbers)):
        if numbers[i] > max_val:
            max_val = numbers[i]
    return max_val

def find_min(numbers):
    min_val = numbers[0]
    for i in range(1, len(numbers)):
        if numbers[i] < min_val:
            min_val = numbers[i]
    return min_val

def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

def search(items, target):
    for i in range(0, len(items)):
        if items[i] == target:
            return i
    return -1

def remove_duplicates(lst):
    result = []
    for item in lst:
        found = False
        for r in result:
            if r == item:
                found = True
        if not found:
            result.append(item)
    return result

def flatten(nested_list):
    result = []
    for item in nested_list:
        if type(item) == list:
            for sub in item:
                result.append(sub)
        else:
            result.append(item)
    return result

def parse_csv_line(line):
    return line.split(",")

def celsius_to_fahrenheit(c):
    return c * 9/5 + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def is_palindrome(s):
    s = s.lower()
    reversed_s = ""
    for i in range(len(s) - 1, -1, -1):
        reversed_s += s[i]
    if s == reversed_s:
        return True
    else:
        return False

def chunk_list(lst, size):
    result = []
    for i in range(0, len(lst), size):
        chunk = []
        for j in range(i, i + size):
            chunk.append(lst[j])
        result.append(chunk)
    return result

def merge_dicts(dict1, dict2):
    result = {}
    for k in dict1:
        result[k] = dict1[k]
    for k in dict2:
        result[k] = dict2[k]
    return result

def safe_divide(a, b):
    return a / b
