class SifarisElementi:
    def __init__(self, mehsul_id, ad, qiymet, miqdar):
        self.mehsul_id = mehsul_id
        self.ad = ad
        self.qiymet = qiymet
        self.miqdar = miqdar
        self.alt_cem = qiymet * miqdar

    def soze_cevir(self):
        return {
            "mehsul_id": self.mehsul_id,
            "ad": self.ad,
            "qiymet": self.qiymet,
            "miqdar": self.miqdar,
            "alt_cem": self.alt_cem
        }