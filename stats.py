"""
Statistical calculations for student grades.
"""

def calculate_median(numbers):
    sorted_num = sorted(numbers)
    n = len(sorted_num)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_num[mid - 1] + sorted_num[mid]) / 2.0
    return sorted_num[mid]
