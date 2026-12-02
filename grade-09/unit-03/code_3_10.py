# marks.py: functions for marks, used by more than one program

def percentage(obtained, total):
    """Return the percentage, rounded to one decimal place."""
    return round(obtained / total * 100, 1)

def grade(percent):
    """Return the grade letter for a percentage."""
    if percent >= 80:
        return "A"
    if percent >= 60:
        return "B"
    if percent >= 40:
        return "C"
    return "F"
