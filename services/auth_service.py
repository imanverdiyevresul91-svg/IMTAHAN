import hashlib
from repositories.json_repository import JsonRepository
from utils.helpers import id_yarat, bugunun_tarixi

class AuthService:
    def __init__(self):
        self.repo = JsonRepository("users.json")

    def qeydiyyat(self, ad, soyad, email, sifre):
        users = self.repo.read()
        for u in users:
            if u["email"] == email:
                return False, "Bu email artiq qeydiyyatdadir!"

        hashed_sifre = hashlib.sha256(sifre.encode()).hexdigest()
        yeni_user = {
            "id": id_yarat(),
            "ad": ad,
            "soyad": soyad,
            "email": email,
            "sifre": hashed_sifre,
            "rol": "customer",
            "created_at": bugunun_tarixi()
        }
        users.append(yeni_user)
        self.repo.write(users)
        return True, "Ugurlu qeydiyyat!"

    def giris(self, email, sifre):
        users = self.repo.read()
        hashed_sifre = hashlib.sha256(sifre.encode()).hexdigest()
        for u in users:
            if u["email"] == email and u["sifre"] == hashed_sifre:
                return True, u
        return False, "Email ve ya sifre yanlistir!"