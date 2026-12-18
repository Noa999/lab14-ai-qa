# Ажил 2 — AI unit testing

## Туршилт 1. Code-only testing

AI: Google Gemini
Огноо: 2026-12-18

### Prompt

Та программ хангамжийн QA инженер.

Дараах Python кодод зориулж pytest unit test бич.
Functional, negative, boundary болон edge-case тестүүдийг хамруул.
Боломжтой хэсэгт pytest.mark.parametrize ашигла.

Тусдаа спецификаци өгөөгүй тул зөвхөн өгөгдсөн кодын
хэрэгжүүлэлтэд үндэслэн хүлээгдэх үр дүнг тодорхойл.
Үндсэн кодыг өөрчлөхгүй. import validators ашигла.

Тестийн бүтэн Python код болон тестүүдийн зорилгыг
товч тайлбарлаж өг.

    def is_valid_email(email):
        if '@' not in email:
            return False
        if email.endswith('@test.com'):
            return False
        return True

    def password_strength(pw):
        if len(pw) < 8:
            return 'weak'
        has_digit = any((c.isdigit() for c in pw))
        has_alpha = any((c.isalpha() for c in pw))
        if has_digit and has_alpha:
            return 'strong'
        return 'medium'

### AI-ийн хариултын гол хэсэг

Gemini нь тусдаа спецификаци байхгүй тул кодын одоогийн
зан төлөвт үндэслэн тестүүд үүсгэсэн.

- Functional: и-мэйл болон нууц үгийн ангилал.
- Negative: хоосон утга, хориглосон домэйн, буруу төрөл.
- Boundary: 7 болон 8 тэмдэгттэй нууц үг.
- Edge-case: олон @ тэмдэгт, Unicode, хоосон зай, урт нууц үг.

AI-ийн тестийн логикийг өөрчлөөгүй.
Зөвхөн кодын тайлбар comment-уудыг товчилсон.

### AI-ийн үүсгэсэн тестийн код


```python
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

```
