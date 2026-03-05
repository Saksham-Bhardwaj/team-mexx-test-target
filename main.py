import os
import sys
import json
import re
import math

def greet(name):
    MSG = "hello, " + name + "! welcome to the app"
    print(MSG)
    return MSG

def calculate_total(items):
    total = 0
    for i in range(len(items)):
        total = total + items[i]["price"] * items[i]["qty"]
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
    f = open("config.json", "r")
    data = json.load(f)
    return data

API_KEY = "sk-1234567890abcdef"
DB_PASSWORD = "admin123"
DEBUG = True

def connect_db():
    connection_string = "postgresql://admin:" + DB_PASSWORD + "@localhost:5432/mydb"
    print("Connecting to: " + connection_string)
    return connection_string

def Format_User_Name(first, last):
    return first.lower() + "." + last.lower()

def validateEmail(email):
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
