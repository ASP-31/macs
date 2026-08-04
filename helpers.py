"""
Helper functions for calculation and formatting.
"""

def calculate_total(numbers, penalty=0):
    return sum(numbers) - penalty

def format_result(name, score):
    return f"Student: {name} | Average Score: {score:.2f}"
