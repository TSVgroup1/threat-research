import csv

with open("history.csv", newline="") as source:
    rows = list(csv.DictReader(source))

by_row = {int(r["row"]): r for r in rows}
old = by_row[10]["value_id"]
writes = [by_row[i]["value_id"] for i in range(11, 22)]

print("Writes", len(writes))
print("Distinct values", len(set(writes)))
print("Returns to old value", writes.count(old))
