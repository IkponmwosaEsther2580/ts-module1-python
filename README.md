# ts-module1-python

**Name:** Esther Ikponmwosa Osayabomwen

**Course:** Data Science, TS Academy

**Module:** 1, Python for Data Science

This repository contains my Module 1 Python assignments: seven small exercises and one larger program, the gradebook.

## Exercises

| Folder | What it does |
|---|---|
| indoor | Printing HELLO, WORLD in lower case |
| tip | A type of calculator that asks for the cost of a meal and the tip percentage, in order to know what to tip in a restaurant |
| bank | prints different amount depending on how to the customers greet |
| coke | A loop that continues until a certain customer pays their due amount|
| fuel | Asks for a fraction like 3/4 and prints the fuel level as a percent. Prints E for 1% or less and F for 99% or more. Asks again if the input is invalid. |
| lines | Counts the lines of code in a .py file given on the command line, skipping blank lines and comments. |
| scores | Reads scores.csv and prints the mean, median, top student and bottom student. |

## Gradebook

gradebook.py reads a CSV file of students, skips rows with invalid scores, gives each student a letter grade (A 90+, B 80+, C 70+, D 60+, F below), prints the class count, mean, median, highest and lowest, and writes report.txt sorted from highest score to lowest.

## How to run

You need Python 3 installed. Open a terminal in the folder of the program you want to run, then use one of these commands:

    python indoor.py
    python tip.py
    python bank.py
    python coke.py
    python fuel.py
    python lines.py somefile.py
    python scores.py

For the gradebook:

    cd gradebook
    python gradebook.py students.csv
