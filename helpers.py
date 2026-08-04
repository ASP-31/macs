"""
Helper functions for calculation and formatting.
"""

def calculate_total(numbers, bonus=0, penalty=0):
    return sum(numbers) + bonus - penalty

def format_result(name, score):
    return f"Student: {name} | Average Score: {score:.2f}"
