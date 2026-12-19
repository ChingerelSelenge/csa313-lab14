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
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """U1: бүх талбараараа ижил мөр.
       U2: нэг staff_id өөр овог/нэртэй хүнд олгогдсон мөр.
    """
    found = []
    seen_rows = set()
    seen_staff = {}

    for n, r in rows:
        # U1: Бүх талбар ижил давхардсан мөр
        key = tuple(r.values())

        if key in seen_rows:
            found.append((n, "U1 яг ижил мөр"))
        else:
            seen_rows.add(key)

        # U2: Нэг staff_id өөр хүний овог/нэртэй давхардсан
        staff_id = r["staff_id"]
        person = (r["lastname"], r["firstname"])

        if staff_id in seen_staff:
            if seen_staff[staff_id] != person:
                found.append((n, "U2 staff_id өөр хүнд давхардсан"))
        else:
            seen_staff[staff_id] = person

    return found


# ------------------------------------------------------------------ Completeness

def is_placeholder(value):
    """Хоосон болон орлуулагч утгыг танина."""
    normalized = value.strip().lower()

    # Латин v үсгийг кирилл ү болгон хэвийн болгоно.
    normalized = normalized.replace("v", "ү")

    return normalized in {
        "",
        "-",
        "0",
        "мэдээлэл байхгүй",
    }


def check_completeness(rows):
    """
    C1: Заавал бөглөх талбар хоосон эсвэл орлуулагч утгатай.
    C2: Optional ext_phone, room талбарт орлуулагч утга оруулсан.
    """
    found = []

    required_fields = [
        "staff_id",
        "lastname",
        "firstname",
        "unit_id",
        "unit_name",
        "job_title",
        "education",
        "email",
        "hire_date",
        "updated_at",
    ]

    optional_fields = [
        "ext_phone",
        "room",
    ]

    for n, r in rows:
        # C1 — Заавал бөглөх талбар
        for field in required_fields:
            value = r.get(field, "")

            if is_placeholder(value):
                found.append((n, f"C1 {field} утга дутуу"))

        # C2 — Optional талбарт орлуулагч утга ашигласан эсэх
        for field in optional_fields:
            raw_value = r.get(field, "")

            # Жинхэнэ хоосон утгыг optional тул зөвшөөрнө.
            # Харин зай, 0, -, мэдээлэл байхгүй зэрэг нь зөрчил.
            if raw_value != "" and is_placeholder(raw_value):
                found.append((n, f"C2 {field} орлуулагч утга"))

    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []

    for n, r in rows:
        # V1: Ажилтны ID нь S + 5 оронтой тоо байх
        staff_id = r.get("staff_id", "").strip()
        if staff_id and not is_placeholder(staff_id):
            if not re.fullmatch(r"S\d{5}", staff_id):
                found.append((n, "V1 staff_id формат буруу"))

        # V2: И-мэйл local@domain.tld хэлбэртэй байх
        email = r.get("email", "").strip()
        if email and not is_placeholder(email):
            if not re.fullmatch(
                r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+",
                email
            ):
                found.append((n, "V2 email формат буруу"))

        # V3: Өрөөний утга 3 оронтой, эсвэл 3 орон + кирилл жижиг үсэг
        room = r.get("room", "").strip()
        if room and not is_placeholder(room):
            if not re.fullmatch(r"\d{3}[а-яёөү]?", room):
                found.append((n, "V3 room формат буруу"))

        # V4: Өргөтгөлийн утас 4 оронтой байх
        phone = r.get("ext_phone", "").strip()
        if phone and not is_placeholder(phone):
            if not re.fullmatch(r"\d{4}", phone):
                found.append((n, "V4 ext_phone формат буруу"))

        # V5: Огноонууд YYYY-MM-DD хэлбэртэй байх
        for field in ("hire_date", "updated_at"):
            value = r.get(field, "").strip()

            if value and not is_placeholder(value):
                try:
                    parsed_date = date.fromisoformat(value)

                    if parsed_date.isoformat() != value:
                        found.append((n, f"V5 {field} огнооны формат буруу"))

                    elif field == "hire_date" and parsed_date > AS_OF:
                        found.append((n, "V6 hire_date ирээдүйн огноо"))

                except ValueError:
                    found.append((n, f"V5 {field} огнооны формат буруу"))

    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []

    allowed_job_titles = {
        "Профессор",
        "Дэд профессор",
        "Ахлах багш",
        "Багш",
        "Туслах багш",
        "Мэргэжилтэн",
        "Ахлах мэргэжилтэн",
        "Нягтлан бодогч",
        "Номын санч",
        "Инженер",
        "Менежер"
    }

    allowed_education = {
        "Бакалавр",
        "Магистр",
        "Доктор"
    }

    missing_values = {"", "-", "0", "мэдээлэл байхгүй"}

    for n, r in rows:
        # S1: Овог, нэр зөвхөн кирилл үсэг болон зураас агуулна.
        for field in ("lastname", "firstname"):
            value = r.get(field, "").strip()

            if value.lower() in missing_values:
                continue

            if not re.fullmatch(r"[А-Яа-яЁёӨөҮү]+(?:-[А-Яа-яЁёӨөҮү]+)*", value):
                found.append((n, f"S1 {field} кирилл формат буруу"))

        # S2: Нэрийн эхлэл, төгсгөл болон дунд илүү зайгүй байна.
        for field in ("lastname", "firstname"):
            value = r.get(field, "")

            if value.lower() in missing_values:
                continue

            if value != value.strip() or "  " in value:
                found.append((n, f"S2 {field} илүү зайтай"))

        # S3: Албан тушаал зөвшөөрөгдсөн жагсаалтад байна.
        job_title = r.get("job_title", "").strip()

        if job_title.lower() not in missing_values:
            if job_title not in allowed_job_titles:
                found.append((n, "S3 job_title зөвшөөрөгдөөгүй"))

        # S4: Боловсрол зөвшөөрөгдсөн жагсаалтад байна.
        education = r.get("education", "").strip()

        if education.lower() not in missing_values:
            if education not in allowed_education:
                found.append((n, "S4 education зөвшөөрөгдөөгүй"))

    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []

    for n, r in rows:
        unit_id = r.get("unit_id", "").strip()
        unit_name = r.get("unit_name", "").strip()

        missing_values = {"", "-", "0", "мэдээлэл байхгүй"}

        # A1: unit_id нь units.csv файлд бүртгэлтэй байх
        if unit_id.lower() not in missing_values:
            if unit_id not in units:
                found.append((n, "A1 unit_id бүртгэлгүй"))

        # A2: unit_name нь тухайн unit_id-ийн нэртэй яг таарах
        if (
            unit_id.lower() not in missing_values
            and unit_name.lower() not in missing_values
            and unit_id in units
        ):
            if unit_name != units[unit_id]:
                found.append((n, "A2 unit_name зөрүүтэй"))

    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    stale_date = date(2024, 9, 1)

    for n, r in rows:
        value = r.get("updated_at", "").strip()

        missing_values = {"", "-", "0", "мэдээлэл байхгүй"}

        if value.lower() in missing_values:
            continue

        try:
            updated_date = date.fromisoformat(value)

            if updated_date < stale_date:
                found.append((n, "T1 updated_at хуучирсан"))

        except ValueError:
            # Огнооны формат буруу эсэхийг Validity шалгана.
            continue

    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    groups = Counter(
        tuple(r.get(field, "").strip() for field in qi)
        for _, r in rows
    )

    found = []

    for n, r in rows:
        key = tuple(r.get(field, "").strip() for field in qi)

        if groups[key] < 2:
            found.append((n, "K1 quasi-identifier бүлэгт ганцаараа байна"))

    return found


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
