import json
import os

DOSYA = "database/carts.json"

class SebetServisi:
    def __init__(self):
        if not os.path.exists(DOSYA):
            os.makedirs(os.path.dirname(DOSYA), exist_ok=True)
            with open(DOSYA, "w") as f:
                json.dump([], f)

    def sebeti_oxu(self):
        with open(DOSYA, "r") as f:
            return json.load(f)

    def sebeti_yaz(self, data):
        with open(DOSYA, "w") as f:
            json.dump(data, f, indent=4)

    def sebete_elave_et(self, musteri_id, mehsul_id, ad, qiymet, miqdar):
        sebetler = self.sebeti_oxu()
        
        # Musterinin sebetini tapiriq ve ya yaradiriq
        musteri_sebetti = None
        for s in sebetler:
            if s["musteri_id"] == musteri_id:
                musteri_sebetti = s
                break
                
        if not musteri_sebetti:
            musteri_sebetti = {"musteri_id": musteri_id, "mehsullar": []}
            sebetler.append(musteri_sebetti)
            
        # Mehsul artiq sebetdedirmi yoxlayiriq
        tapildi = False
        for m in musteri_sebetti["mehsullar"]:
            if m["mehsul_id"] == mehsul_id:
                m["miqdar"] += miqdar
                tapildi = True
                break
                
        if not tapildi:
            musteri_sebetti["mehsullar"].append({
                "mehsul_id": mehsul_id,
                "ad": ad,
                "qiymet": qiymet,
                "miqdar": miqdar
            })
            
        self.sebeti_yaz(sebetler)
        print("Mehsul sebete elave olundu!")