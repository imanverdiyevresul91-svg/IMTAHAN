import re

def validate_name(name):
    if not name or len(name.strip()) == 0:
        return False, "Ad ve ya soyad bos ola bilmez!"
    return True, ""

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        return False, "Email formati yanlistir!"
    return True, ""

def validate_password(password):
    if len(password) < 8:
        return False, "Sifre en azi 8 simvol olmalidir!"
    if not any(char.isupper() for char in password):
        return False, "Sifrede en azi 1 boyuk herf olmalidir!"
    if not any(char.islower() for char in password):
        return False, "Sifrede en azi 1 kicik herf olmalidir!"
    if not any(char.isdigit() for char in password):
        return False, "Sifrede en azi 1 reqem olmalidir!"
    return True, ""

def validate_price(price):
    try:
        val = float(price)
        if val <= 0:
            return False, "Qiymet 0-dan boyuk olmalidir!"
        return True, ""
    except ValueError:
        return False, "Qiymet reqem olmalidir!"