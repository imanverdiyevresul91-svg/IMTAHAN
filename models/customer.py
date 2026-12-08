from models.user import User

class Customer(User):
    def __init__(self, user_id, ad, soyad, email, sifre, created_at=""):
        super().__init__(user_id, ad, soyad, email, sifre, rol="customer", created_at=created_at)

    def get_dashboard(self):
        return "Musteri Paneline Xos Geldiniz!"