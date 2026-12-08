from repositories.json_repository import JsonRepository
from models.order import Order
from utils.helpers import id_yarat, bugunun_tarixi

class OrderService:
    def __init__(self):
        self.repo = JsonRepository("orders.json")
        self.prod_repo = JsonRepository("products.json")

    def sifaris_yarat(self, musteri_id, sebet_mehsullari, adres):
        products = self.prod_repo.read()
        
        # Stok yoxlanisi ve azaldilmasi
        for item in sebet_mehsullari:
            for p in products:
                if p["id"] == item["mehsul_id"]:
                    if p["stok"] < item["miqdar"]:
                        return False, f"Stokda kifayet qeder {p['ad']} yoxdur!"
                    p["stok"] -= item["miqdar"]
                    
        self.prod_repo.write(products)
        
        cem = sum(m["qiymet"] * m["miqdar"] for m in sebet_mehsullari)
        orders = self.repo.read()
        yeni = Order(id_yarat(), musteri_id, sebet_mehsullari, cem, adres, "Pending", bugunun_tarixi())
        orders.append(yeni.soze_cevir())
        self.repo.write(orders)
        return True, "Sifarisiniz ugurla qebul edildi!"

    def hamisini_getir(self):
        return self.repo.read()

    def musteri_sifarisleri(self, musteri_id):
        return [o for o in self.repo.read() if o["musteri_id"] == musteri_id]

    def status_deyis(self, sifaris_id, yeni_status):
        orders = self.repo.read()
        for o in orders:
            if o["sifaris_id"] == sifaris_id:
                o["status"] = yeni_status
                self.repo.write(orders)
                return "Status yenilendi!"
        return "Sifaris tapilmadi!"