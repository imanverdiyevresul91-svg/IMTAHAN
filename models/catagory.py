class Kateqoriya:
    def __init__(self, cat_id, ad, aciqlama):
        self.id = cat_id
        self.ad = ad
        self.aciqlama = aciqlama

    def soze_cevir(self):
        return {
            "id": self.id,
            "ad": self.ad,
            "aciqlama": self.aciqlama
        }