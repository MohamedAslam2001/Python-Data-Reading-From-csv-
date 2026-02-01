"""
Hello from LivePreso :)
This file reads data from a CSV file and calculates statistics.
Beginner-friendly version with clear structure.
"""

import csv

# Path of the CSV file (same folder)
path = "./titanic.csv"


def read_passengers():
    with open(path, newline="") as file:
        passengers = list(csv.DictReader(file))
        return passengers


def number_of_passengers():
    passengers = read_passengers()
    return len(passengers)


def total_fare_paid():
    passengers = read_passengers()
    total = 0.0

    for p in passengers:
        if p["Fare"]:
            total += float(p["Fare"])

    return round(total, 4)


def median_fare():
    passengers = read_passengers()

    fares = []
    for p in passengers:
        if p["Fare"]:
            fares.append(float(p["Fare"]))

    fares.sort()
    n = len(fares)
    mid = n // 2

    if n % 2 == 0:
        return (fares[mid - 1] + fares[mid]) / 2
    else:
        return fares[mid]


def cherbourg_survival_rate():
    passengers = read_passengers()

    cherbourg_passengers = []
    for p in passengers:
        if p["Embarked"] == "C":
            cherbourg_passengers.append(p)

    survived = []
    for p in cherbourg_passengers:
        if p["Survived"] == "1":
            survived.append(p)

    return len(survived) / len(cherbourg_passengers)


def passenger_class_by_survival():
    passengers = read_passengers()
    survival_rate = {}

    for cls in ["1", "2", "3"]:
        class_passengers = []
        for p in passengers:
            if p["Pclass"] == cls:
                class_passengers.append(p)

        survived = []
        for p in class_passengers:
            if p["Survived"] == "1":
                survived.append(p)

        survival_rate[int(cls)] = len(survived) / len(class_passengers)

    sorted_classes = sorted(
        survival_rate.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return [cls for cls, rate in sorted_classes]

