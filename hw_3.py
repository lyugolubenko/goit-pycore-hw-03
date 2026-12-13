import re

def normalize_phone(phone_number):
    """
    Нормалізує номер телефону до стандартного формату '+380XXXXXXXXX',
    видаляючи всі зайві символи.
    """
    cleaned_phone = re.sub(r"\D", "", phone_number)

    if cleaned_phone.startswith("380"):
        sanitized_phone = "+" + cleaned_phone
    elif cleaned_phone.startswith("0"):
        sanitized_phone = "+38" + cleaned_phone
    else:
        sanitized_phone = "+" + cleaned_phone

    if len(sanitized_phone) != 13 or not sanitized_phone.startswith("+380"):
        return ""

    return sanitized_phone


# Тестування функції normalize_phone:
raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
