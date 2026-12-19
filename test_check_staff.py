"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (
    load,
    check_uniqueness,
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity
)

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

def test_u2_same_staff_id_different_person_is_found():
    rows = rows_of(
        row(),
        row(lastname="Дорж", firstname="Бат", email="dorj@example.edu")
    )
    result = check_uniqueness(rows)

    assert (3, "U2 staff_id өөр хүнд давхардсан") in result


def test_u2_same_staff_id_same_person_is_not_reported():
    rows = rows_of(
        row(),
        row(email="bold.new@example.edu")
    )
    result = check_uniqueness(rows)

    assert not any("U2" in reason for _, reason in result)

def test_completeness_missing_required_value_is_found():
    rows = rows_of(
        row(),
        row(email="")
    )

    result = check_completeness(rows)

    assert (3, "C1 email утга дутуу") in result


def test_completeness_placeholder_values_are_found():
    rows = rows_of(
        row(),
        row(lastname=" "),
        row(firstname="-"),
        row(unit_id="0"),
        row(education="мэдээлэл байхгүй")
    )

    result = check_completeness(rows)

    assert (3, "C1 lastname утга дутуу") in result
    assert (4, "C1 firstname утга дутуу") in result
    assert (5, "C1 unit_id утга дутуу") in result
    assert (6, "C1 education утга дутуу") in result


def test_completeness_optional_fields_can_be_empty():
    rows = rows_of(
        row(ext_phone="", room="")
    )

    assert check_completeness(rows) == []

def test_validity_invalid_staff_id_is_found():
    rows = rows_of(row(), row(staff_id="ABC123"))
    result = check_validity(rows)

    assert (3, "V1 staff_id формат буруу") in result


def test_validity_invalid_email_is_found():
    rows = rows_of(row(), row(email="invalid-email"))
    result = check_validity(rows)

    assert (3, "V2 email формат буруу") in result


def test_validity_invalid_room_and_phone_are_found():
    rows = rows_of(
        row(),
        row(room="12", ext_phone="12345")
    )
    result = check_validity(rows)

    assert (3, "V3 room формат буруу") in result
    assert (3, "V4 ext_phone формат буруу") in result


def test_validity_invalid_date_is_found():
    rows = rows_of(row(), row(hire_date="2025/01/15"))
    result = check_validity(rows)

    assert (3, "V5 hire_date огнооны формат буруу") in result


def test_validity_future_hire_date_is_found():
    rows = rows_of(row(), row(hire_date="2026-10-01"))
    result = check_validity(rows)

    assert (3, "V6 hire_date ирээдүйн огноо") in result


def test_validity_valid_values_are_not_reported():
    rows = rows_of(
        row(
            staff_id="S10001",
            email="bold.b@example.edu",
            room="321а",
            ext_phone="1234",
            hire_date="2015-09-01",
            updated_at="2026-03-01"
        )
    )

    assert check_validity(rows) == []

def test_consistency_latin_name_is_found():
    rows = rows_of(row(), row(lastname="Smith"))

    result = check_consistency(rows)

    assert (3, "S1 lastname кирилл формат буруу") in result


def test_consistency_extra_spaces_are_found():
    rows = rows_of(row(), row(firstname="Бат  Болд"))

    result = check_consistency(rows)

    assert (3, "S2 firstname илүү зайтай") in result


def test_consistency_invalid_job_title_is_found():
    rows = rows_of(row(), row(job_title="Захирал"))

    result = check_consistency(rows)

    assert (3, "S3 job_title зөвшөөрөгдөөгүй") in result


def test_consistency_invalid_education_is_found():
    rows = rows_of(row(), row(education="Бүрэн дунд"))

    result = check_consistency(rows)

    assert (3, "S4 education зөвшөөрөгдөөгүй") in result


def test_consistency_valid_values_are_not_reported():
    rows = rows_of(
        row(
            lastname="Бат-Эрдэнэ",
            firstname="Болд",
            job_title="Ахлах багш",
            education="Магистр"
        )
    )

    assert check_consistency(rows) == []

def test_accuracy_unknown_unit_id_is_found():
    rows = rows_of(row(), row(unit_id="U99"))

    units = {
        "U01": "Компьютерийн ухааны тэнхим"
    }

    result = check_accuracy(rows, units)

    assert (3, "A1 unit_id бүртгэлгүй") in result


def test_accuracy_mismatched_unit_name_is_found():
    rows = rows_of(
        row(),
        row(
            unit_id="U01",
            unit_name="Мэдээллийн технологийн тэнхим"
        )
    )

    units = {
        "U01": "Компьютерийн ухааны тэнхим"
    }

    result = check_accuracy(rows, units)

    assert (3, "A2 unit_name зөрүүтэй") in result


def test_accuracy_valid_unit_information_is_not_reported():
    rows = rows_of(
        row(
            unit_id="U01",
            unit_name="Компьютерийн ухааны тэнхим"
        )
    )

    units = {
        "U01": "Компьютерийн ухааны тэнхим"
    }

    assert check_accuracy(rows, units) == []


def test_accuracy_unknown_unit_does_not_duplicate_name_error():
    rows = rows_of(row(), row(unit_id="U99", unit_name="Тодорхойгүй"))

    units = {
        "U01": "Компьютерийн ухааны тэнхим"
    }

    result = check_accuracy(rows, units)

    assert result == [(3, "A1 unit_id бүртгэлгүй")]

def test_timeliness_old_updated_date_is_found():
    rows = rows_of(
        row(),
        row(updated_at="2023-08-15")
    )

    result = check_timeliness(rows)

    assert (3, "T1 updated_at хуучирсан") in result


def test_timeliness_boundary_date_is_not_reported():
    rows = rows_of(
        row(updated_at="2024-09-01")
    )

    assert check_timeliness(rows) == []


def test_timeliness_recent_date_is_not_reported():
    rows = rows_of(
        row(updated_at="2026-03-01")
    )

    assert check_timeliness(rows) == []


def test_timeliness_missing_date_is_not_checked():
    rows = rows_of(
        row(updated_at="")
    )

    assert check_timeliness(rows) == []

def test_k_anonymity_unique_combination_is_found():
    rows = rows_of(
        row(),
        row(unit_id="U02", job_title="Менежер", education="Доктор")
    )

    result = k_anonymity(rows)

    assert len(result) == 2
    assert all(reason.startswith("K1") for _, reason in result)


def test_k_anonymity_repeated_combination_is_not_reported():
    rows = rows_of(
        row(),
        row(email="bold2@example.edu")
    )

    assert k_anonymity(rows) == []


def test_k_anonymity_custom_quasi_identifiers():
    rows = rows_of(
        row(),
        row(email="bold2@example.edu"),
        row(education="Доктор")
    )

    result = k_anonymity(rows, qi=("unit_id", "education"))

    assert result == [
        (4, "K1 quasi-identifier бүлэгт ганцаараа байна")
    ]

def test_completeness_optional_placeholder_values_are_found():
    rows = rows_of(
        row(ext_phone="0"),
        row(room="-"),
        row(room="мэдээлэл байхгvй"),
        row(room=" "),
    )

    result = check_completeness(rows)

    assert (2, "C2 ext_phone орлуулагч утга") in result
    assert (3, "C2 room орлуулагч утга") in result
    assert (4, "C2 room орлуулагч утга") in result
    assert (5, "C2 room орлуулагч утга") in result


def test_completeness_c2_detects_all_staff_optional_placeholders():
    rows = load("staff.csv")

    result = check_completeness(rows)

    c2_rows = [
        n for n, reason in result
        if reason.startswith("C2")
    ]

    assert c2_rows == [
        53, 85, 91, 94, 95, 152, 199, 219, 233, 259
    ]