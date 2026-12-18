# Ажил 2 — Зөвхөн кодоос тест үүсгэх туршилт

**AI:** ChatGPT  
**Model:** GPT-6  
**Огноо:** 2026-12-18

## Prompt

Доорх Python кодыг шинжилж, pytest ашиглан автомат тестүүд үүсгэ.

ЧУХАЛ:
- Зөвхөн код дээр үндэслэ.
- Docstring, бизнесийн шаардлага, гаднын спецификац байхгүй гэж үз.
- Кодын одоогийн үйлдэлд тохирсон тестүүд бич.
- Positive, negative болон boundary test cases оруул.
- Бүх боломжит үндсэн нөхцөлийг хамар.
- Тестүүдийг `tests_ai_code_only/test_validators.py` файлд шууд хадгалж болох бүрэн Python кодоор гарга.
- Тест бүрийн зорилгыг товч тайлбарла.

## Код

```python
def is_valid_email(email):
    if email.count("@") != 1:
        return False

    local_part, domain = email.split("@")

    if not local_part:
        return False

    if "." not in domain:
        return False

    if domain == "test.com":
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

## AI-ийн хариулт

Доорх нь **Ажил 2 — Зөвхөн кодоос тест үүсгэх туршилт**-д зориулсан `pytest` тестийн бүрэн код юм.

Энэ туршилтад бизнесийн шаардлага, docstring болон гаднын спецификац ашиглахгүй. Зөвхөн өгөгдсөн Python кодын одоогийн үйлдлийг шалгана.

## **1. Тестийн файл**

Файлын зам:

`tests_ai_code_only/test_validators.py`

```
        ("user@.com", True),           # Домэйн цэгээр эхэлсэн        ("user@domain.", True),        # Домэйн цэгээр төгссөн        ("user@sub.test.com", True),   # test.com-той яг тэнцүү биш        ("@test.com", False),          # Хоёр нөхцөл зэрэг хангагдсан        ("", False),                   # Хоосон string    ])def test_is_valid_email(email, expected):    """Email шалгах функцийн эерэг, сөрөг болон хязгаарын тохиолдлууд."""    assert is_valid_email(email) == expected# ==========================================# password_strength() TESTS# ==========================================@pytest.mark.parametrize(    "password, expected",    [        # Weak password        ("", "weak"),        ("abc", "weak"),        ("1234567", "weak"),        ("Ab1", "weak"),        # Boundary test cases        ("abcdefgh", "medium"),        # 8 тэмдэгт, зөвхөн үсэг        ("12345678", "medium"),        # 8 тэмдэгт, зөвхөн тоо        ("abcdefg1", "strong"),        # 8 тэмдэгт, үсэг ба тоо        # Medium password        ("abcdefghijk", "medium"),        ("1234567890", "medium"),        ("!@#$%^&*()", "medium"),        # Strong password        ("Password1", "strong"),        ("abc12345", "strong"),        ("12345abc", "strong"),        # Additional boundary cases        ("Abcdefg!", "medium"),        # Үсэгтэй боловч тоогүй        ("1234567!", "medium"),        # 8 тэмдэгт, тоотой боловч үсэггүй        ("ééééééé1", "strong"),        # Unicode үсэг ба тоо    ])def test_password_strength(password, expected):    """Нууц үгийн урт, үсэг болон тооны нөхцөлийг шалгах."""    assert password_strength(password) == expected
```

## **2. Тестүүдийн хамрах хүрээ**

### **2.1.&#x20;**`is_valid_email()`**&#x20;функц**

| Шалгах нөхцөл        | Тестийн жишээ       | Хүлээгдэж буй үр дүн |
| -------------------- | ------------------- | -------------------- |
| `@` байхгүй          | `usergmail.com`     | False                |
| Нэгээс олон `@`      | `user@@gmail.com`   | False                |
| Local part хоосон    | `@gmail.com`        | False                |
| Domain-д цэг байхгүй | `user@gmailcom`     | False                |
| Domain `test.com`    | `user@test.com`     | False                |
| Зөв бүтэцтэй         | `user@gmail.com`    | True                 |
| Domain цэгээр эхлэх  | `user@.com`         | True                 |
| Domain цэгээр төгсөх | `user@domain.`      | True                 |
| Subdomain            | `user@sub.test.com` | True                 |
| Хоосон string        | `""`                | False                |

### **2.2.&#x20;**`password_strength()`**&#x20;функц**

| Шалгах нөхцөл             | Тестийн жишээ | Хүлээгдэж буй үр дүн |
| ------------------------- | ------------- | -------------------- |
| 8-аас бага тэмдэгт        | `abc`         | weak                 |
| Яг 8 тэмдэгт, зөвхөн үсэг | `abcdefgh`    | medium               |
| Яг 8 тэмдэгт, зөвхөн тоо  | `12345678`    | medium               |
| Үсэг болон тоо агуулсан   | `abc12345`    | strong               |
| Зөвхөн үсэг               | `abcdefghijk` | medium               |
| Зөвхөн тоо                | `1234567890`  | medium               |
| Зөвхөн тусгай тэмдэгт     | `!@#$%^&*()`  | medium               |
| Unicode үсэг болон тоо    | `ééééééé1`    | strong               |

## **3. Тест ажиллуулах**

Төслийн бүтэц:

```
project/
│
├── validators.py
│
└── tests_ai_code_only/
    └── test_validators.py
```

Терминал дээр:

```
pip install pytest
```

Тест ажиллуулах:

```
pytest tests_ai_code_only/test_validators.py -v
```

Тестийн үр дүнг файлд хадгалах:

```
pytest tests_ai_code_only/test_validators.py -v \
    2>&1 | tee results/pytest-code-only.txt
```

## **4. Туршилтын онцлог**

Энэ туршилтад дараах зарчмыг баримталсан.

- **Code-based testing:** Кодын нөхцөл, буцаах утгад үндэслэсэн.
- **Positive testing:** Зөвшөөрөгдөх оролтуудыг шалгасан.
- **Negative testing:** Нөхцөл хангаагүй оролтуудыг шалгасан.
- **Boundary testing:** Ялангуяа нууц үгийн 8 тэмдэгтийн заагийг шалгасан.
- **Branch coverage:** Функцүүдийн үндсэн `if/else` салааллуудыг хамарсан.

**Анхаарах зүйл:** `is_valid_email()` функцийн хувьд `user@.com`, `user@domain.` зэрэг имэйл хаягуудыг `True` гэж шалгасан. Учир нь код эдгээрийг тусгайлан хориглоогүй. Энэ нь бодит имэйлийн стандартаар зөв эсэхийг шалгаж байгаа биш, зөвхөн кодын одоогийн үйлдлийг баталгаажуулж байгаа хэрэг юм.

Мөн `validators.py` нь тестийн файлтай ижил түвшний хавтаст байрлана гэж үзсэн. Өөр нэртэй бол import хэсгийг өөрчлөх шаардлагатай.
