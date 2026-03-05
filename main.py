import os
import json


def greet(name):
    msg = "hello, " + name + "! welcome to the app"
    print(msg)
    return msg


def calculate_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    tax = total * 0.08
    total = total + tax
    return total


def process_data(data):
    result = []
    for item in data:
        if item["type"] == "A":
            result.append(item["value"] * 2)
        elif item["type"] == "B":
            result.append(item["value"] * 3)
        elif item["type"] == "C":
            result.append(item["value"] * 4)
    return result


def read_config():
    with open("config.json", "r") as f:
        data = json.load(f)
    return data


def connect_db():
    db_password = os.environ.get("DB_PASSWORD", "")
    connection_string = f"postgresql://admin:{db_password}@localhost:5432/mydb"
    print("Connecting to database...")
    return connection_string


def format_user_name(first, last):
    return first.lower() + "." + last.lower()


def validate_email(email):
    if "@" in email:
        return True
    return False


if __name__ == "__main__":
    greet("world")
    items = [{"price": 10, "qty": 2}, {"price": 5, "qty": 3}]
    print("Total: " + str(calculate_total(items)))

    data = [{"type": "A", "value": 10}, {"type": "B", "value": 5}]
    print(process_data(data))

    config = read_config()
    print(config)
