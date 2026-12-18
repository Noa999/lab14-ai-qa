import csv
import re
import sys
from collections import defaultdict


def check_data(filename):
    with open(filename, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    issues = []

    # 1. Мөрийн тоо
    if len(rows) != 20:
        issues.append(f"Мөрийн тоо: {len(rows)}, 20 байх ёстой")

    # 2. И-мэйлийн давхардал
    emails = defaultdict(list)

    for i, row in enumerate(rows, start=2):
        email = row["email"].strip().lower()
        if email:
            emails[email].append(i)

    for email, numbers in emails.items():
        if len(numbers) > 1:
            issues.append(f"Мөр {numbers}: {email} давхардсан")

    for i, row in enumerate(rows, start=2):

        # 3. И-мэйлийн формат
        email = row["email"].strip()
        if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            issues.append(f"Мөр {i}: email={email} - буруу формат")

        # 4. Насны муж
        try:
            age = int(row["age"])
            if not 0 < age < 120:
                issues.append(f"Мөр {i}: age={age} - мужаас гадуур")
        except ValueError:
            issues.append(f"Мөр {i}: нас бүхэл тоо биш")

        # 5. Хоосон талбар
        for field in ["name", "email", "age", "country", "role"]:
            if not row[field].strip():
                issues.append(f"Мөр {i}: {field} хоосон")

    for issue in issues:
        print(issue)

    print(f"Нийт өгөгдлийн мөр: {len(rows)}")
    print(f"Нийт асуудал: {len(issues)}")


if __name__ == "__main__":
    check_data(sys.argv[1])
