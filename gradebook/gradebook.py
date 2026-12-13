import sys
import csv
import statistics 

def get_filename():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    return filename


def read_students(filename):
    students = []
    try:
        with open(filename) as file:
            reader = csv.DictReader(file)
            for row in reader:
                name = row["name"]
                course = row["course"]
                text = row["score"]
                try:
                    score = int(text)
                except ValueError:
                    print(f'Skipping {name}: score "{text}" is not a number')
                    continue
                students.append({"name": name, "course": course, "score": score})
    except FileNotFoundError:
        sys.exit("File does not exist")
    return students


def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def print_stats(students):
    scores = []
    for student in students:
        scores.append(student["score"])

    print(f"Students: {len(students)}")
    if not scores:
        print("Mean: N/A")
        print("Median: N/A")
        print("Highest: N/A")
        print("Lowest: N/A")
        return

    highest = max(students, key=lambda student: student["score"])
    lowest = min(students, key=lambda student: student["score"])

    print(f"Mean: {statistics.mean(scores)}")
    print(f"Median: {statistics.median(scores)}")
    print(f"Highest: {highest['name']} ({highest['score']})")
    print(f"Lowest: {lowest['name']} ({lowest['score']})")


def write_report(students):
    ranked = sorted(students, key=lambda student: student["score"], reverse=True)
    with open("report.txt", "w") as file:
        for student in ranked:
            grade = letter(student["score"])
            file.write(f"{student['name']},{student['score']},{grade}\n")
    print("Report saved to report.txt")

def main():
    filename = get_filename()
    students = read_students(filename)
    if len(students) == 0:
        sys.exit("No valid students found")
    print_stats(students)
    write_report(students)


if __name__ == "__main__":
    main()
