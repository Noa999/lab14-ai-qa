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

## Туршилт 2. Specification-based testing

AI: ChatGPT
Загвар: GPT-6.2 Sol
Огноо: 2026-12-18

### Prompt

Та программ хангамжийн QA инженер.

validators.py файлын docstring нь бизнесийн спецификаци юм.
Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич.
Functional, negative, boundary болон edge-case тестүүдийг
хамруулж pytest.mark.parametrize ашигла.

Тодорхойгүй шаардлагыг тусад нь тэмдэглэ.
Үндсэн кодыг өөрчлөхгүйгээр pytest тестүүд үүсгэ.

### AI-д өгсөн эх файл


```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"

```

### AI-ийн хариулт

ChatGPT нь спецификацид үндэслэн 43 тест үүсгэсэн.
И-мэйлийн @ тэмдэгтийн тоо, домэйнд цэг байгаа эсэх,
local part хоосон эсэх, хориглосон домэйн болон
нууц үгийн ангиллыг шалгах тестүүд багтсан.

Тодорхойгүй хоёр нөхцөл:

- A@TEST.COM: домэйны том жижиг үсгийн ялгааг заагаагүй.
- a@.com: домэйны хэсэг хоосон байж болох эсэхийг заагаагүй.

Эдгээрийг тусдаа тестээр шалгаж, үр дүн гарсны дараа
спецификацийн тайлбарыг сонгож үндэслэл бичнэ.

### AI-ийн үүсгэсэн тестийн код


```python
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
    assert validators.is_valid_email("a@.com") is False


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

```
