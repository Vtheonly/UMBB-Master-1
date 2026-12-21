from datetime import date
from statistics import mean, median, pstdev, stdev


def calculate_age(birthdate, reference_date=None, *, reference_year=None):
    """Return completed years, subtracting one if the birthday is still ahead."""
    if reference_year is not None or isinstance(reference_date, int):
        year = reference_year if reference_year is not None else reference_date
        return year - birthdate.year
    today = date.today() if reference_date is None else reference_date
    if birthdate > today:
        raise ValueError("Birth date cannot be in the future")
    birthday_pending = (today.month, today.day) < (birthdate.month, birthdate.day)
    return today.year - birthdate.year - int(birthday_pending)


def enrich_student_data(students, reference_date=None, *, reference_year=None):
    """Add age and arithmetic mean without changing the original records."""
    if reference_year is not None or isinstance(reference_date, int):
        year = reference_year if reference_year is not None else reference_date
        return [dict(s, age=year-s["birthdate"].year, average=round(mean(s["grades"]), 2)) for s in students]
    return [dict(student, age=calculate_age(student["birthdate"], reference_date),
                 average=mean(student["grades"])) for student in students]


def compute_cohort_statistics(students):
    """Compute statistics across the entire generated class, without early rounding."""
    averages = [student["average"] for student in students]
    ages = [student["age"] for student in students]
    return {
        "mean": mean(averages),
        "median": median(averages),
        "population_stdev": pstdev(averages),
        "stdev": round(stdev(averages), 2) if len(averages)>1 else None,
        "sample_stdev": stdev(averages) if len(averages) > 1 else None,
        "min_average": min(averages),
        "max_average": max(averages),
        "mean_age": mean(ages)
    }
