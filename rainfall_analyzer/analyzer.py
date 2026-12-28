import csv
from datetime import datetime


def load_data(filename):
    rainfall_data = []
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rainfall_data.append(row)
    return rainfall_data


def validate_data(data):
    def check1():
        line = 1
        for row in data:
            line += 1
            if row["date"] == "":
                raise ValueError(f"Missing date at row {line}")
            if row["rainfall_mm"] == "":
                raise ValueError(f"Missing rainfall value at row {line}")
        return True

    def check_date():
        line = 1
        try:
            for row in data:
                line += 1
                Date = datetime.strptime(row["date"], "%Y-%m-%d").date()
        except (ValueError, TypeError):
            raise ValueError(f"Invalid date at row {line}")
        return True
    
    def check_numeric():
        try:
            line = 1
            for row in data:
                line += 1
                rainfall_float = float(row["rainfall_mm"])
                if rainfall_float < 0:
                    raise ValueError
            return True
        except (TypeError, ValueError):
            raise ValueError(f"Invalid rainfall value at row {line}")
        
    if check1() and check_date() and check_numeric():
        return True


