import pytest
import datetime
from project import (calculate_average, calculate_total, get_monthly_rainfall, get_max_rainfall, count_rainy_days, longest_dry_spell, plot_monthly_rainfall)


def test_calculate_total():
    data = [
        {"date": "2025-01-01", "rainfall_mm": "0.5"},
        {"date": "2025-01-02", "rainfall_mm": "4.8"},
        {"date": "2025-01-04", "rainfall_mm": "9.2"}
    ]
    assert calculate_total(data) == 14.50

def test_calculate_average():
    data = [
        {"date": "2025-01-01", "rainfall_mm": "0.5"},
        {"date": "2025-01-02", "rainfall_mm": "4.8"},
        {"date": "2025-01-04", "rainfall_mm": "9.2"}
    ]
    assert calculate_average(data) == 4.83

def test_get_max_rainfal():
    data = [
        {"date": "2025-01-01", "rainfall_mm": "0.5"},
        {"date": "2025-01-02", "rainfall_mm": "4.8"},
        {"date": "2025-01-04", "rainfall_mm": "9.2"}
    ]
    assert get_max_rainfall(data) == (9.20, datetime.date(2025, 1, 4))


def test_get_monthly_rainfall():
    data = [
        {"date": "2025-01-01", "rainfall_mm": "0.5"},
        {"date": "2025-01-02", "rainfall_mm": "9.2"},
        {"date": "2025-02-02", "rainfall_mm": "4.1"},
        {"date": "2025-02-04", "rainfall_mm": "3.5"},
        {"date": "2025-03-03", "rainfall_mm": "5.0"},
        {"date": "2025-03-09", "rainfall_mm": "7.5"}
    ]
    assert get_monthly_rainfall(data) == {
        'January': 9.70,
        'February': 7.60,
        'March': 12.50
        }

def test_count_rainy_days():
    data = [
        {"date": "2025-01-01", "rainfall_mm": "0.5"},
        {"date": "2025-01-02", "rainfall_mm": "1.8"},
        {"date": "2025-01-04", "rainfall_mm": "9.2"}
    ]
    assert count_rainy_days(data) == 2
    assert count_rainy_days(data, threshold=2.0) == 1


def test_longest_dry_spell():
    data = [
        {"date": "2025-01-01", "rainfall_mm": "0.5"},
        {"date": "2025-01-02", "rainfall_mm": "0.2"},
        {"date": "2025-01-03", "rainfall_mm": "0.5"},
        {"date": "2025-01-04", "rainfall_mm": "1.0"},
        {"date": "2025-01-05", "rainfall_mm": "3.0"},
        {"date": "2025-01-06", "rainfall_mm": "2.7"}
    ]
    assert longest_dry_spell(data) == 3

def test_plot_monthly_rainfall(tmp_path):
    chart = tmp_path / "chart.png"
    plot_monthly_rainfall({"January": 10.0, "February": 20.0}, str(chart))
    assert chart.exists()
