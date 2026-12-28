import sys
from fetch_data import fetch_data
from analyzer import load_data, validate_data
from datetime import datetime
import matplotlib.pyplot as plt
from pathlib import Path



def main():
    if len(sys.argv) != 2:
        sys.exit(f"Usage: python project.py 'City name'")
    city = sys.argv[1].strip().title()
    filename = Path("data") / f"rainfall_{city.lower().replace(" ", "_")}.csv"
    filename.parent.mkdir(exist_ok=True)
    try:
        if not Path(filename).exists():
            fetch_data(city, filename)
        data = load_data(filename)
        validate_data(data)
    except ValueError as error:
        sys.exit(error)

    monthly = get_monthly_rainfall(data)
    for months, total in monthly.items():
        print(f"{months}: {total}mm")
    plot_monthly_rainfall(monthly, city)
    print("Chart showing rainfall saved to monthly_rainfall.png")
    max_rain, max_date = get_max_rainfall(data)
    print(f"Highest Recorded Rainfall: {max_rain}mm \nRecorded Date: {max_date}")
    print(f"Total Rainfall: {calculate_total(data)}mm")
    print(f"Average Rainfall: {calculate_average(data)}mm")
    print(f"Rainy Days: {count_rainy_days(data)} days")
    print(f"Longest Dry Spell: {longest_dry_spell(data)} days")

def calculate_total(data):
    try:
        total_rainfall = 0
        for row in data:
            rainfall = float(row["rainfall_mm"])
            total_rainfall += rainfall
        return round(total_rainfall, 2)

    except (TypeError, ValueError):
        raise ValueError("Invalid data input")


def calculate_average(data):
    total_rainfall = 0
    count = 0

    for row in data:
        count += 1
        rainfall = float(row["rainfall_mm"])
        total_rainfall += rainfall
        avg_rainfail = round(total_rainfall / count, 2)
    return avg_rainfail


def get_max_rainfall(data):
    max_rainfall = 0
    max_date = None

    for row in data:
        rainfall = float(row["rainfall_mm"])
        date = datetime.strptime(row["date"], "%Y-%m-%d").date()
        if rainfall > max_rainfall:
            max_rainfall = round(rainfall, 2)
            max_date = date
    return max_rainfall, max_date


def get_monthly_rainfall(data):
    monthly_totals = {}

    for row in data:
        rainfall = float(row["rainfall_mm"])
        date = datetime.strptime(row["date"], "%Y-%m-%d").date()
        month = date.strftime("%B")
        monthly_totals[month] = monthly_totals.get(month, 0) + rainfall

    return {month: round(total, 2) for month, total in monthly_totals.items()}


def plot_monthly_rainfall(monthly_totals, city, filename="monthly_rainfall.png"):
    months = list((monthly_totals.keys()))
    totals = list((monthly_totals.values()))

    plt.figure(figsize=(10, 5))
    plt.bar(months, totals, color="steelblue")
    plt.title(f"Monthly Rainfall in {city}, 2025")
    plt.xlabel("Month")
    plt.ylabel("Rainfall (mm)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()


def count_rainy_days(data, threshold=1.0):
    rainy_days = 0
    for row in data:
        rainfall = float(row["rainfall_mm"])
        if rainfall >= threshold:
            rainy_days += 1
    return rainy_days


def longest_dry_spell(data, threshold=1.0):
    longest = 0
    current = 0

    for row in data:
        rainfall = float(row["rainfall_mm"])
        if rainfall < threshold:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest

if __name__ == "__main__":
    main()
