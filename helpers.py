"""
Helper functions for calculation and formatting.
"""

def calculate_total(numbers, bonus=5):
    return sum(numbers) + bonus

def format_result(name, score):
    return f"Student: {name} | Average Score: {score:.2f}"
