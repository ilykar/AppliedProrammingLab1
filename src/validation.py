def validate_email(email):
    # TODO: реализовать проверку email
    return '@' in email

def validate_phone(phone):
    return len(phone) >= 10
# Дополнительные функции валидации
def validate_age(age):
    return 0 <= age <= 150
