"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд

import pytest

from check_staff import (
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


def codes(found):
    return {reason.split()[0] for _, reason in found}


# Uniqueness

def test_u2_conflicting_staff_id():
    rows = rows_of(row(), row(firstname="Сүх"))
    assert codes(check_uniqueness(rows)) == {"U2"}


# Completeness

@pytest.mark.parametrize("changes, expected", [
    ({"email": ""}, "C1"),
    ({"room": "мэдээлэл байхгvй"}, "C2"),
    ({"ext_phone": "0"}, "C2"),
])
def test_completeness_detects_missing(changes, expected):
    assert expected in codes(check_completeness(rows_of(row(**changes))))


def test_completeness_clean():
    rows = rows_of(row(ext_phone="", room=""))
    assert check_completeness(rows) == []


# Validity

@pytest.mark.parametrize("changes, expected", [
    ({"staff_id": "X123"}, "V1"),
    ({"email": "invalid-email"}, "V2"),
    ({"email": "a@example.com,b@example.com"}, "V2"),
    ({"ext_phone": "123"}, "V3"),
    ({"room": "321a"}, "V4"),
    ({"hire_date": "2025-02-30"}, "V5"),
    ({"hire_date": "2026-9-1"}, "V5"),
    ({"hire_date": "2026-09-02"}, "V6"),
])
def test_validity_detects_invalid(changes, expected):
    assert expected in codes(check_validity(rows_of(row(**changes))))


def test_validity_clean_and_boundary():
    rows = rows_of(row(room="321а", hire_date="2026-09-01"))
    assert check_validity(rows) == []


def test_validity_ignores_missing_values():
    rows = rows_of(row(email="", ext_phone="0", room="-"))
    assert check_validity(rows) == []


# Consistency

@pytest.mark.parametrize("changes, expected", [
    ({"firstname": "Бoлд"}, "S1"),
    ({"lastname": " Бат"}, "S2"),
    ({"education": "Master"}, "S3"),
    ({"job_title": "Developer"}, "S4"),
])
def test_consistency_detects_errors(changes, expected):
    assert expected in codes(check_consistency(rows_of(row(**changes))))


def test_consistency_clean():
    assert check_consistency(rows_of(row())) == []


# Accuracy

UNITS = {"U01": "Компьютерийн ухааны тэнхим"}


def test_accuracy_unknown_unit():
    assert codes(
        check_accuracy(rows_of(row(unit_id="U99")), UNITS)
    ) == {"A1"}


def test_accuracy_wrong_unit_name():
    assert codes(
        check_accuracy(rows_of(row(unit_name="Буруу нэр")), UNITS)
    ) == {"A2"}


def test_accuracy_clean():
    assert check_accuracy(rows_of(row()), UNITS) == []


# Timeliness

def test_timeliness_stale():
    rows = rows_of(row(updated_at="2024-08-31"))
    assert codes(check_timeliness(rows)) == {"T1"}


def test_timeliness_boundary():
    rows = rows_of(row(updated_at="2024-09-01"))
    assert check_timeliness(rows) == []


def test_timeliness_invalid_date_not_counted():
    rows = rows_of(row(updated_at="invalid"))
    assert check_timeliness(rows) == []


# k-anonymity

def test_k_anonymity_unique_group():
    rows = rows_of(
        row(),
        row(staff_id="S10002"),
        row(staff_id="S10003", education="Доктор"),
    )
    assert k_anonymity(rows) == [4]


def test_k_anonymity_no_unique_group():
    rows = rows_of(row(), row(staff_id="S10002"))
    assert k_anonymity(rows) == []
