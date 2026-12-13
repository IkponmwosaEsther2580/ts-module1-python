import csv
import statistics

students = []

with open("scores.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name" : row["name"], "score": int(row["score"])})

scores = []
for student in students:
    scores.append(student["score"])

mean = statistics.mean(scores)
median = statistics.median(scores)

top = students[0]
bottom = students[0]
for student in students:
    if student["score"] > top["score"]:
        top = student
    if student["score"] < bottom["score"]:
        bottom = student

print(f"Mean: {mean}")
print(f"Median: {median}")
print(f"Top: {top['name']} ({top['score']})")
print(f"Bottom: {bottom['name']} ({bottom['score']})")