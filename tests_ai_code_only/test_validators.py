import pytest
import validators


# is_valid_email тестүүд

@pytest.mark.parametrize(
    "email, expected",
    [
        ("user@example.com", True),
        ("admin@company.mn", True),
        ("a@b.co", True),
        ("userexample.com", False),
        ("plainaddress", False),
        ("", False),
        ("user@test.com", False),
        ("admin@test.com", False),
        ("@test.com", False),
        ("@", True),
        ("user@TEST.COM", True),
        ("user@test.com ", True),
        ("user@sub.test.com", True),
        ("user@test.com.mn", True),
        ("test.com@example.com", True),
        ("a@@b.com", True),
        ("   @   ", True),
    ],
)
def test_is_valid_email(email, expected):
    assert validators.is_valid_email(email) is expected


@pytest.mark.parametrize(
    "invalid_input",
    [None, 123, ["a@b.com"], {"email": "a@b.com"}],
)
def test_is_valid_email_invalid_types(invalid_input):
    with pytest.raises(TypeError):
        validators.is_valid_email(invalid_input)


# password_strength тестүүд

@pytest.mark.parametrize(
    "pw, expected",
    [
        ("abc12345", "strong"),
        ("Password1", "strong"),
        ("P@ssw0rd!", "strong"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!@#$%^&*", "medium"),
        ("abcdef!@", "medium"),
        ("123456!@", "medium"),
        ("", "weak"),
        ("a1", "weak"),
        ("a1b2c3d", "weak"),
        ("1234567", "weak"),
        ("abcdefg", "weak"),
        ("abcdef12", "strong"),
        ("ABCDEFGH", "medium"),
        ("00000000", "medium"),
        ("        ", "medium"),
        ("нууцүг12", "strong"),
        ("нууцүгээ", "medium"),
        ("²²²²²²²²", "medium"),
        ("a" * 1000, "medium"),
        ("a" * 500 + "1" * 500, "strong"),
        ("abc 1234", "strong"),
        ("       1", "medium"),
    ],
)
def test_password_strength(pw, expected):
    assert validators.password_strength(pw) == expected


@pytest.mark.parametrize("invalid_input", [None, 12345678, 12.34])
def test_password_strength_invalid_types(invalid_input):
    with pytest.raises(TypeError):
        validators.password_strength(invalid_input)
