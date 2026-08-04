"""
Simple Student Grade Calculator CLI
"""
from helpers import calculate_total, format_result

def main():
    student_name = "Alex"
    scores = [85, 92, 78, 90]
    
    total = calculate_total(scores)
    average = total / len(scores)
    
    print(format_result(student_name, average))

if __name__ == "__main__":
    main()
