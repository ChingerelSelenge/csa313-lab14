
import pytest

from validators import is_valid_email, password_strength


# ==========================================
# is_valid_email() тестүүд
# ==========================================

@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "student@must.edu.mn",
        "a@b.co",
    ],
)
def test_valid_email_returns_true(email):
    """Зөв бүтэцтэй и-мэйл хаягийг зөвшөөрнө."""
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "userexample.com",
        "",
        "@example.com",
    ],
)
def test_invalid_email_without_valid_local_part(email):
    """@ байхгүй эсвэл @-ийн өмнөх хэсэг хоосон бол False."""
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "user@@example.com",
        "user@example@com",
    ],
)
def test_email_must_contain_exactly_one_at_symbol(email):
    """И-мэйлд @ тэмдэгт яг нэг байна."""
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "user@example",
        "student@must",
    ],
)
def test_email_domain_must_contain_dot(email):
    """@-ийн дараах домэйн дор хаяж нэг цэгтэй байна."""
    assert is_valid_email(email) is False


def test_test_com_domain_is_rejected():
    """Дотоод test.com домэйныг зөвшөөрөхгүй."""
    assert is_valid_email("user@test.com") is False


# ==========================================
# password_strength() тестүүд
# ==========================================

@pytest.mark.parametrize(
    "password",
    [
        "",
        "abc",
        "1234567",
        "Abc1234",
    ],
)
def test_password_shorter_than_8_is_weak(password):
    """8-аас богино нууц үг weak байна."""
    assert password_strength(password) == "weak"


@pytest.mark.parametrize(
    "password",
    [
        "abcdefgh",
        "12345678",
    ],
)
def test_password_without_digit_or_letter_is_medium(password):
    """8 ба түүнээс урт боловч тоо эсвэл үсэг дутуу бол medium."""
    assert password_strength(password) == "medium"


@pytest.mark.parametrize(
    "password",
    [
        "abc12345",
        "Password1",
        "1234abcd",
    ],
)
def test_password_with_digit_and_letter_is_strong(password):
    """8 ба түүнээс урт, тоо болон үсэгтэй бол strong."""
    assert password_strength(password) == "strong"


def test_password_length_boundary_at_8():
    """Нууц үгийн урт яг 8 байх заагийг шалгана."""
    assert password_strength("abcdefgh") == "medium"
    assert password_strength("abc12345") == "strong"
