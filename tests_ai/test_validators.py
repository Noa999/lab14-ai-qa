import pytest
import validators


@pytest.mark.parametrize("email", [
    "user@example.com",
    "a@b.co",
    "admin@company.mn",
    "user.name@example.com",
    "user+tag@example.com",
    "user@sub.test.com",
])
def test_valid_email(email):
    assert validators.is_valid_email(email) is True


@pytest.mark.parametrize("email", [
    "",
    "plainaddress",
    "user.example.com",
])
def test_email_missing_at(email):
    assert validators.is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "a@@b.com",
    "a@b@c.com",
    "a@b.com@c.org",
])
def test_email_multiple_at(email):
    assert validators.is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "a@localhost",
    "user@company",
    "a.b@localhost",
    "a@",
])
def test_email_domain_without_dot(email):
    assert validators.is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "@example.com",
    "@b.co",
])
def test_email_empty_local_part(email):
    assert validators.is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "user@test.com",
    "admin@test.com",
])
def test_email_blocked_domain(email):
    assert validators.is_valid_email(email) is False


def test_email_blocked_domain_uppercase():
    assert validators.is_valid_email("A@TEST.COM") is False


def test_email_empty_domain_label():
    # Specification does not prohibit empty domain labels.
    assert validators.is_valid_email("a@.com") is True


@pytest.mark.parametrize("pw", [
    "",
    "a",
    "1234567",
    "abc1234",
    "abcdefg",
])
def test_password_weak(pw):
    assert validators.password_strength(pw) == "weak"


@pytest.mark.parametrize("pw", [
    "abcdefgh",
    "12345678",
    "!@#$%^&*",
    "abcdef!@",
    "123456!@",
    "a" * 100,
])
def test_password_medium(pw):
    assert validators.password_strength(pw) == "medium"


@pytest.mark.parametrize("pw", [
    "abcdef12",
    "abc12345",
    "Password1",
    "P@ssw0rd!",
    "нууцүг12",
    "a" * 100 + "1",
])
def test_password_strong(pw):
    assert validators.password_strength(pw) == "strong"


@pytest.mark.parametrize("pw, expected", [
    ("abc1234", "weak"),
    ("abc12345", "strong"),
    ("abcdefgh", "medium"),
    ("abc123456", "strong"),
])
def test_password_length_boundary(pw, expected):
    assert validators.password_strength(pw) == expected
