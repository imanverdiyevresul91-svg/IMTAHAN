import json
import os
import uuid


class CategoryService:

  def __init__(self):
    self.fayl_yolu = "database/categories.json"
    if not os.path.exists("database"):
      os.makedirs("database")
    if not os.path.exists(self.fayl_yolu):
      with open(self.fayl_yolu, "w") as f:
        json.dump([], f)

  def kateqoriya_elave_et(self, ad, aciqlama):
    if not ad:
      return False, "Kateqoriya adi bos ola bilmez!"

    with open(self.fayl_yolu, "r") as f:
      kateqoriyalar = json.load(f)

    yeni_id = str(uuid.uuid4())[:8]
    yeni_kateqoriya = {"id": yeni_id, "ad": ad, "aciqlama": aciqlama}

    kateqoriyalar.append(yeni_kateqoriya)

    with open(self.fayl_yolu, "w") as f:
      json.dump(kateqoriyalar, f, indent=4)

    return True, "Kateqoriya elave olundu!"

  def hamisini_getir(self):
    with open(self.fayl_yolu, "r") as f:
      return json.load(f)