ids = [101, 102, 101, 103, 102, 104]
unique = []
for i in ids:
    if i not in unique:
        unique.append(i)
print(unique)

text = "the cat and the hat and the bat"
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
print(freq)

salaries = [50000, 72000, 72000, 65000, 40000]
unique = set(salaries)
unique.remove(max(unique))
print(max(unique))

text = "A man, a plan, a canal: Panama"
cleaned = ""
for ch in text:
    if ch.isalnum():
        cleaned += ch.lower()
if cleaned == cleaned[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")


a = {"Ravi", "Asha", "Meena"}
b = {"Asha", "Kiran", "Meena"}
print("Both:", a & b)
print("Only A:", a - b)
print("All customers:", a | b)

students = [
    ("Asha", "A"),
    ("Ravi", "B"),
    ("Meena", "A"),
    ("Kiran", "C")
]
groups = {}
for name, grade in students:
    groups.setdefault(grade, []).append(name)
print(groups)

emps = [
    {"name": "Asha", "salary": 50000},
    {"name": "Ravi", "salary": 72000},
    {"name": "Meena", "salary": 65000}
]
emps.sort(key=lambda e: e["salary"], reverse=True)
print(emps)

nested = [[1, 2], [3], [4, 5, 6]]
flat = []
for sub in nested:
    for x in sub:
        flat.append(x)
print(flat)

def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
print(add_item("pen"))
print(add_item("book"))

import copy
orig = [[1, 2], [3, 4]]
shallow = orig.copy()
deep = copy.deepcopy(orig)
orig[0].append(99)
print("Original:", orig)
print("Shallow:", shallow)
print("Deep:", deep)

def bill(*prices, **options):
    total = sum(prices)
    discount = options.get("discount", 0)
    return total - (total * discount / 100)
print(bill(100, 250, 150, discount=10))
print(bill(100, 250))

def squares(n):
    for i in range(n):
        yield i * i
total = sum(squares(10_000_000))
print(total)

def read_age(text):
    try:
        age = int(text)
        if not 0 <= age <= 120:
            raise ValueError("Age out of range")
    except ValueError as e:
        print("Invalid:", e)
        return None
    else:
        return age
    finally:
        print("Check finished")
print(read_age("25"))
print(read_age("500"))

class InsufficientFunds(Exception):
    pass
def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFunds(
            f"Short by {amount - balance}"
        )
    return balance - amount
try:
    withdraw(1000, 1500)
except InsufficientFunds as e:
    print("Error:", e)

try:
    with open("config.txt", "r") as f:
        data = f.read()
except FileNotFoundError:
    print("File not found, using defaults")
    data = ""
print(len(data))

from datetime import datetime
with open("app.log", "a") as f:
    f.write(
        f"{datetime.now():%Y-%m-%d %H:%M:%S} - Job started\n"
    )
print("Log added successfully")

count = 0
with open("server.log", "r") as f:
    for line in f:
        if "ERROR" in line:
            count += 1
print(count)

from collections import Counter
with open("feedback.txt", "r") as f:
    words = f.read().lower().split()
print(Counter(words).most_common(3))

import csv
totals = {}
with open("sales.csv", newline="") as f:
    for row in csv.DictReader(f):
        revenue = int(row["Units"]) * float(row["Price"])
        totals[row["Region"]] = (
            totals.get(row["Region"], 0) + revenue
        )
with open("summary.csv", "w", newline="") as out:
    w = csv.writer(out)
    w.writerow(["Region", "Revenue"])
    for region, rev in totals.items():
        w.writerow([region, rev])
print("Summary created successfully")

import json
with open("students.json", "r") as f:
    students = json.load(f)
for s in students:
    s["avg"] = sum(s["marks"]) / len(s["marks"])
with open("out.json", "w") as f:
    json.dump(students, f, indent=4)
print("JSON file updated successfully")

from collections import deque
with open("server.log", "r") as f:
    last5 = deque(f, maxlen=5)
print("".join(last5))
