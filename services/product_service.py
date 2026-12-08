from repositories.json_repository import JsonRepository
from models.product import Product
from utils.helpers import id_yarat, bugunun_tarixi

class ProductService:
    def __init__(self):
        self.repo = JsonRepository("products.json")

    def elave_et(self, ad, aciqlama, qiymet, stok, cat_id):
        products = self.repo.read()
        yeni = Product(id_yarat(), ad, aciqlama, qiymet, stok, cat_id, True, bugunun_tarixi())
        products.append(yeni.soze_cevir())
        self.repo.write(products)
        return "Mehsul ugurla elave edildi!"

    def hamisini_getir(self):
        return self.repo.read()

    def aktivleri_getir(self):
        return [p for p in self.repo.read() if p["aktiv"]]

    def sil(self, prod_id):
        products = self.repo.read()
        for p in products:
            if p["id"] == prod_id:
                p["aktiv"] = False
                self.repo.write(products)
                return "Mehsul silindi (deaktiv edildi)!"
        return "Mehsul tapilmadi!"