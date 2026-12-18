#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import unicodedata
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]



REQUIRED = (
    "staff_id", "lastname", "firstname", "unit_id",
    "unit_name", "job_title", "education", "email",
    "hire_date", "updated_at",
)

EDUCATIONS = {"Бакалавр", "Магистр", "Доктор"}

JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш",
    "Багш", "Туслах багш", "Мэргэжилтэн",
    "Ахлах мэргэжилтэн", "Нягтлан бодогч",
    "Номын санч", "Инженер", "Менежер",
}

PLACEHOLDERS = {
    "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй",
}

STALE_BEFORE = date(2024, 9, 1)


def value_present(value):
    value = value.strip().lower()
    return bool(value) and value not in PLACEHOLDERS


def parse_date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def is_cyrillic_letter(char):
    return char.isalpha() and "CYRILLIC" in unicodedata.name(char, "")


# Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    identities = {}

    for n, r in rows:
        key = tuple(sorted(r.items()))

        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)

        sid = r["staff_id"]
        name = (r["lastname"], r["firstname"])

        if value_present(sid) and all(value_present(v) for v in name):
            if sid in identities and identities[sid] != name:
                found.append((n, "U2 ID өөр хүнд давхар олгогдсон"))
            else:
                identities[sid] = name

    return found


# Completeness
def check_completeness(rows):
    found = []

    for n, r in rows:
        for field, value in r.items():
            normalized = value.strip().lower()

            if normalized in PLACEHOLDERS:
                found.append((n, f"C2 {field} орлуулагч утгатай"))
            elif field in REQUIRED and not normalized:
                found.append((n, f"C1 {field} хоосон"))

    return found


# Validity
def check_validity(rows):
    found = []

    for n, r in rows:
        sid = r["staff_id"]
        if value_present(sid) and not re.fullmatch(r"S[0-9]{5}", sid):
            found.append((n, "V1 staff_id формат буруу"))

        email = r["email"]
        if value_present(email) and not re.fullmatch(
            r"[^@\s,;]+@[^@\s,;]+\.[^@\s,;.]+", email
        ):
            found.append((n, "V2 email формат буруу"))

        phone = r["ext_phone"]
        if value_present(phone) and not re.fullmatch(r"[0-9]{4}", phone):
            found.append((n, "V3 ext_phone формат буруу"))

        room = r["room"]
        if value_present(room):
            valid_room = bool(re.fullmatch(r"[0-9]{3}", room))
            if len(room) == 4:
                valid_room = (
                    bool(re.fullmatch(r"[0-9]{3}", room[:3]))
                    and is_cyrillic_letter(room[-1])
                    and room[-1].islower()
                )
            if not valid_room:
                found.append((n, "V4 room формат буруу"))

        for field in ("hire_date", "updated_at"):
            value = r[field]
            if not value_present(value):
                continue

            parsed = parse_date(value)
            if parsed is None:
                found.append((n, f"V5 {field} формат буруу"))
            elif field == "hire_date" and parsed > AS_OF:
                found.append((n, "V6 hire_date ирээдүйн огноо"))

    return found


# Consistency
def check_consistency(rows):
    found = []

    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]
            if not value_present(value):
                continue

            if any(
                not is_cyrillic_letter(c)
                and c != "-"
                and not c.isspace()
                for c in value
            ):
                found.append((n, f"S1 {field} кирилл бус тэмдэгт"))

            if any(c.isspace() for c in value):
                found.append((n, f"S2 {field} илүү зайтай"))

        if value_present(r["education"]) and r["education"] not in EDUCATIONS:
            found.append((n, "S3 education ангилал буруу"))

        if value_present(r["job_title"]) and r["job_title"] not in JOB_TITLES:
            found.append((n, "S4 job_title ангилал буруу"))

    return found


# Accuracy
def check_accuracy(rows, units):
    found = []

    for n, r in rows:
        uid = r["unit_id"]
        name = r["unit_name"]

        if not value_present(uid):
            continue

        if uid not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))
        elif value_present(name) and units[uid] != name:
            found.append((n, "A2 unit_name лавлахтай зөрсөн"))

    return found


# Timeliness
def check_timeliness(rows):
    found = []

    for n, r in rows:
        value = r["updated_at"]

        if not value_present(value):
            continue

        parsed = parse_date(value)

        if parsed is not None and parsed < STALE_BEFORE:
            found.append((n, "T1 шинэчлэл 2 жилээс хэтэрсэн"))

    return found


# De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    keys = [
        (n, tuple(r[field] for field in qi))
        for n, r in rows
    ]
    counts = Counter(key for _, key in keys)

    return [n for n, key in keys if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
