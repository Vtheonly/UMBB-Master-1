from datetime import date, timedelta
import random


def generate_random_birthdate(start_year=2000, end_year=2006, *, rng=None):
    """Choose one day uniformly from the inclusive year range."""
    rng = random if rng is None else rng
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    return start + timedelta(days=rng.randint(0, (end - start).days))


def generate_students(num_students=10, seed=101):
    """Generate IDs, birth dates and exactly three grades per student."""
    rng = random.Random(seed)
    students = []
    for i in range(1, num_students + 1):
        students.append({
            "student_id": f"STU_{i:03d}",
            "birthdate": generate_random_birthdate(rng=rng),
            "grades": [round(rng.uniform(0, 20), 2) for _ in range(3)]
        })
    return students
