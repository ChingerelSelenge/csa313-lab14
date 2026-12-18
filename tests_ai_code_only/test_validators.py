
import pytest

from validators import is_valid_email, password_strength


# ==========================================
# is_valid_email() TESTS
# ==========================================

@pytest.mark.parametrize(
    "email, expected",
    [
        # Positive test cases
        ("user@gmail.com", True),
        ("john.doe@example.org", True),
        ("user123@domain.co", True),

        # Negative test cases
        ("usergmail.com", False),       # @ тэмдэг байхгүй
        ("user@@gmail.com", False),    # Олон @ тэмдэгтэй
        ("@gmail.com", False),         # Local part хоосон
        ("user@test.com", False),      # test.com домэйн
        ("user@gmailcom", False),      # Домэйнд цэг байхгүй

        # Boundary test cases
        ("a@b.c", True),               # Хамгийн энгийн зөв бүтэц
        ("user@.com", True),           # Домэйн цэгээр эхэлсэн
        ("user@domain.", True),        # Домэйн цэгээр төгссөн
        ("user@sub.test.com", True),   # test.com-той яг тэнцүү биш
        ("@test.com", False),          # Хоёр нөхцөл зэрэг хангагдсан
        ("", False),                   # Хоосон string
    ]
)
def test_is_valid_email(email, expected):
    """Email шалгах функцийн эерэг, сөрөг болон хязгаарын тохиолдлууд."""
    assert is_valid_email(email) == expected


# ==========================================
# password_strength() TESTS
# ==========================================

@pytest.mark.parametrize(
    "password, expected",
    [
        # Weak password
        ("", "weak"),
        ("abc", "weak"),
        ("1234567", "weak"),
        ("Ab1", "weak"),

        # Boundary test cases
        ("abcdefgh", "medium"),        # 8 тэмдэгт, зөвхөн үсэг
        ("12345678", "medium"),        # 8 тэмдэгт, зөвхөн тоо
        ("abcdefg1", "strong"),        # 8 тэмдэгт, үсэг ба тоо

        # Medium password
        ("abcdefghijk", "medium"),
        ("1234567890", "medium"),
        ("!@#$%^&*()", "medium"),

        # Strong password
        ("Password1", "strong"),
        ("abc12345", "strong"),
        ("12345abc", "strong"),

        # Additional boundary cases
        ("Abcdefg!", "medium"),        # Үсэгтэй боловч тоогүй
        ("1234567!", "medium"),        # 8 тэмдэгт, тоотой боловч үсэггүй
        ("ééééééé1", "strong"),        # Unicode үсэг ба тоо
    ]
)
def test_password_strength(password, expected):
    """Нууц үгийн урт, үсэг болон тооны нөхцөлийг шалгах."""
    assert password_strength(password) == expected
