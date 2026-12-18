
import csv
import re
import sys


def check_data(filename):
    errors = []

    required_columns = ["user_id", "full_name", "email", "age"]
    seen_user_ids = set()
    seen_emails = set()

    try:
        with open(filename, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != required_columns:
                print("ERROR: CSV баганын бүтэц буруу байна.")
                print(f"Expected: {required_columns}")
                print(f"Actual: {reader.fieldnames}")
                return False

            rows = list(reader)

            if len(rows) != 20:
                errors.append(
                    f"Row count: expected 20, found {len(rows)}"
                )

            for row_number, row in enumerate(rows, start=2):

                # 1. Давхардсан user_id
                user_id = row["user_id"].strip()

                if not user_id:
                    errors.append(
                        f"Row {row_number}: user_id is empty"
                    )
                elif user_id in seen_user_ids:
                    errors.append(
                        f"Row {row_number}: duplicate user_id '{user_id}'"
                    )
                else:
                    seen_user_ids.add(user_id)

                # 2. Давхардсан email
                email = row["email"].strip()

                if not email:
                    errors.append(
                        f"Row {row_number}: email is empty"
                    )
                elif email in seen_emails:
                    errors.append(
                        f"Row {row_number}: duplicate email '{email}'"
                    )
                else:
                    seen_emails.add(email)

                # 3. Email формат
                if email and not re.fullmatch(
                    r"[^@\s]+@[^@\s]+\.[^@\s]+",
                    email
                ):
                    errors.append(
                        f"Row {row_number}: invalid email '{email}'"
                    )

                # 4. Age муж
                age = row["age"].strip()

                if not age:
                    errors.append(
                        f"Row {row_number}: age is empty"
                    )
                else:
                    try:
                        age_value = int(age)

                        if not 0 < age_value < 120:
                            errors.append(
                                f"Row {row_number}: age out of range '{age}'"
                            )

                    except ValueError:
                        errors.append(
                            f"Row {row_number}: age is not an integer '{age}'"
                        )

                # 5. Хоосон full_name
                full_name = row["full_name"].strip()

                if not full_name:
                    errors.append(
                        f"Row {row_number}: full_name is empty"
                    )

    except FileNotFoundError:
        print(f"ERROR: File not found: {filename}")
        return False

    if errors:
        print(f"DATA QUALITY CHECK FAILED: {filename}")
        print(f"Total errors: {len(errors)}")

        for error in errors:
            print(f"- {error}")

        return False

    print(f"DATA QUALITY CHECK PASSED: {filename}")
    print(f"Total records: {len(rows)}")
    print("All data quality checks passed.")

    return True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python check_data.py <csv_file>")
        sys.exit(2)

    success = check_data(sys.argv[1])
    sys.exit(0 if success else 1)
