import json
import os
import uuid
import hashlib
import datetime

USERS_FAYL = "users.json"
PRODUCTS_FAYL = "products.json"
CATEGORIES_FAYL = "categories.json"
ORDERS_FAYL = "orders.json"
CARTS_FAYL = "carts.json"

for fayl in [USERS_FAYL, PRODUCTS_FAYL, CATEGORIES_FAYL, ORDERS_FAYL, CARTS_FAYL]:
    if not os.path.exists(fayl):
        with open(fayl, "w") as f:
            json.dump([], f)


def fayl_oxu(fayl):
    try:
        with open(fayl, "r") as f:
            return json.load(f)
    except:
        return []


def fayl_yaz(fayl, data):
    with open(fayl, "w") as f:
        json.dump(data, f, indent=4)


def sifre_hash(sifre):
    return hashlib.sha256(sifre.encode()).hexdigest()


def yeni_id():
    return str(uuid.uuid4())[:8]


def tarix():
    return str(datetime.date.today())


# Ilkin admin
users = fayl_oxu(USERS_FAYL)
if not any(u.get("rol") == "admin" for u in users):
    users.append({
        "id": yeni_id(),
        "ad": "Super",
        "soyad": "Admin",
        "email": "admin@mail.com",
        "sifre": sifre_hash("Admin123"),
        "rol": "admin",
        "blok": False,
        "tarix": tarix()
    })
    fayl_yaz(USERS_FAYL, users)

# Ilkin kateqoriyalar
cats = fayl_oxu(CATEGORIES_FAYL)
if not cats:
    cats = [
        {"id": yeni_id(), "ad": "Electronics", "aciqlama": "Telefon ve kompyuter"},
        {"id": yeni_id(), "ad": "Clothing", "aciqlama": "Geyim"},
        {"id": yeni_id(), "ad": "Books", "aciqlama": "Kitablar"}
    ]
    fayl_yaz(CATEGORIES_FAYL, cats)


def main():
    while True:
        print("\n=== E-COMMERCE SISTEMI ===")
        print("1. Qeydiyyat")
        print("2. Giris")
        print("0. Cixis")

        secim = input("Secim: ").strip()

        if secim == "1":
            ad = input("Ad: ").strip()
            soyad = input("Soyad: ").strip()
            email = input("Email: ").strip()
            sifre = input("Sifre (min 8 simvol): ").strip()

            if not ad or not soyad or not email or len(sifre) < 8:
                print("Xeta: Melumatlari duzgun daxil edin!")
                continue

            users = fayl_oxu(USERS_FAYL)
            if any(u["email"] == email for u in users):
                print("Xeta: Bu email artiq var!")
                continue

            users.append({
                "id": yeni_id(),
                "ad": ad,
                "soyad": soyad,
                "email": email,
                "sifre": sifre_hash(sifre),
                "rol": "customer",
                "blok": False,
                "tarix": tarix()
            })
            fayl_yaz(USERS_FAYL, users)
            print("Qeydiyyat ugurlu oldu!")

        elif secim == "2":
            email = input("Email: ").strip()
            sifre = input("Sifre: ").strip()
            users = fayl_oxu(USERS_FAYL)

            istifadeci = None
            for u in users:
                if u["email"] == email and u["sifre"] == sifre_hash(sifre):
                    istifadeci = u
                    break

            if not istifadeci:
                print("Email ve ya sifre yanlisdir!")
                continue

            if istifadeci.get("blok", False):
                print("Hesabiniz bloklanib!")
                continue

            print(f"Xos geldiniz, {istifadeci['ad']}!")

            if istifadeci["rol"] == "admin":
                while True:
                    print("\n--- ADMIN MENYU ---")
                    print("1. Mehsullara bax")
                    print("2. Mehsul elave et")
                    print("3. Kateqoriya elave et")
                    print("4. Sifarisler bax")
                    print("5. Musterini blokla/ac")
                    print("0. Cixis")
                    a_sec = input("Secim: ").strip()

                    if a_sec == "1":
                        prods = fayl_oxu(PRODUCTS_FAYL)
                        for p in prods:
                            print(f"ID: {p['id']} | Ad: {p['ad']} | Qiymet: {p['qiymet']} | Stok: {p['stok']}")

                    elif a_sec == "2":
                        ad = input("Mehsul adi: ").strip()
                        aciqlama = input("Aciqlama: ").strip()
                        qiymet_str = input("Qiymet: ").strip()
                        stok_str = input("Stok: ").strip()

                        cats = fayl_oxu(CATEGORIES_FAYL)
                        for c in cats:
                            print(f"Kat ID: {c['id']} - {c['ad']}")
                        cat_id = input("Kateqoriya ID: ").strip()

                        try:
                            qiymet = float(qiymet_str)
                            stok = int(stok_str)
                            if qiymet <= 0 or stok < 0 or not ad:
                                print("Xeta: Deyerler duzgun deyil!")
                                continue
                        except:
                            print("Xeta: Qiymet ve stok reqem olmalidir!")
                            continue

                        prods = fayl_oxu(PRODUCTS_FAYL)
                        prods.append({
                            "id": yeni_id(),
                            "ad": ad,
                            "aciqlama": aciqlama,
                            "qiymet": qiymet,
                            "stok": stok,
                            "cat_id": cat_id,
                            "tarix": tarix()
                        })
                        fayl_yaz(PRODUCTS_FAYL, prods)
                        print("Mehsul elave olundu!")

                    elif a_sec == "3":
                        c_ad = input("Kateqoriya adi: ").strip()
                        c_aciqlama = input("Aciqlama: ").strip()
                        if not c_ad:
                            print("Ad bos ola bilmez!")
                            continue
                        cats = fayl_oxu(CATEGORIES_FAYL)
                        cats.append({
                            "id": yeni_id(),
                            "ad": c_ad,
                            "aciqlama": c_aciqlama
                        })
                        fayl_yaz(CATEGORIES_FAYL, cats)
                        print("Kateqoriya elave olundu!")

                    elif a_sec == "4":
                        orders = fayl_oxu(ORDERS_FAYL)
                        for o in orders:
                            print(f"Order ID: {o['id']} | Musteri: {o['musteri_id']} | Cem: {o['cem']} | Status: {o['status']}")

                    elif a_sec == "5":
                        u_list = fayl_oxu(USERS_FAYL)
                        for u in u_list:
                            if u["rol"] == "customer":
                                print(f"ID: {u['id']} | Ad: {u['ad']} | Email: {u['email']} | Blok: {u.get('blok', False)}")
                        m_id = input("Musteri ID: ").strip()
                        for u in u_list:
                            if u["id"] == m_id and u["rol"] == "customer":
                                u["blok"] = not u.get("blok", False)
                                fayl_yaz(USERS_FAYL, u_list)
                                print("Status deyisdirildi!")
                                break

                    elif a_sec == "0":
                        break

            else:
                while True:
                    print("\n--- MUSTERI MENYU ---")
                    print("1. Mehsullara bax")
                    print("2. Sebete mehsul elave et")
                    print("3. Sebete bax ve sifaris et")
                    print("4. Sifarislerim")
                    print("0. Cixis")
                    c_sec = input("Secim: ").strip()

                    if c_sec == "1":
                        prods = fayl_oxu(PRODUCTS_FAYL)
                        for p in prods:
                            print(f"ID: {p['id']} | Ad: {p['ad']} | Qiymet: {p['qiymet']} | Stok: {p['stok']}")

                    elif c_sec == "2":
                        p_id = input("Mehsul ID: ").strip()
                        miq_str = input("Miqdar: ").strip()
                        try:
                            miq = int(miq_str)
                            if miq <= 0:
                                print("Miqdar 0-dan boyuk olmalidir!")
                                continue
                        except:
                            print("Miqdar tam eded olmalidir!")
                            continue

                        prods = fayl_oxu(PRODUCTS_FAYL)
                        secilen = None
                        for p in prods:
                            if p["id"] == p_id:
                                secilen = p
                                break

                        if not secilen:
                            print("Mehsul tapilmadi!")
                            continue
                        if secilen["stok"] < miq:
                            print("Stokda kifayet qeder mehsul yoxdur!")
                            continue

                        carts = fayl_oxu(CARTS_FAYL)
                        sebet = None
                        for c in carts:
                            if c["musteri_id"] == istifadeci["id"]:
                                sebet = c
                                break
                        if not sebet:
                            sebet = {"musteri_id": istifadeci["id"], "mehsullar": []}
                            carts.append(sebet)

                        tapildi = False
                        for m in sebet["mehsullar"]:
                            if m["mehsul_id"] == secilen["id"]:
                                m["miqdar"] += miq
                                tapildi = True
                                break
                        if not tapildi:
                            sebet["mehsullar"].append({
                                "mehsul_id": secilen["id"],
                                "ad": secilen["ad"],
                                "qiymet": secilen["qiymet"],
                                "miqdar": miq
                            })

                        fayl_yaz(CARTS_FAYL, carts)
                        print("Sebete elave olundu!")

                    elif c_sec == "3":
                        carts = fayl_oxu(CARTS_FAYL)
                        sebet = None
                        for c in carts:
                            if c["musteri_id"] == istifadeci["id"]:
                                sebet = c
                                break

                        if not sebet or not sebet["mehsullar"]:
                            print("Sebetiniz bosdur!")
                            continue

                        cem = 0
                        for m in sebet["mehsullar"]:
                            alt = m["qiymet"] * m["miqdar"]
                            cem += alt
                            print(f"{m['ad']} x {m['miqdar']} = {alt}")
                        print(f"Cem: {cem}")

                        tesdiq = input("Sifarisi tesdiq edirsiniz? (he/yox): ").strip().lower()
                        if tesdiq == "he":
                            unvan = input("Unvan: ").strip()
                            prods = fayl_oxu(PRODUCTS_FAYL)
                            for m in sebet["mehsullar"]:
                                for p in prods:
                                    if p["id"] == m["mehsul_id"]:
                                        p["stok"] -= m["miqdar"]
                            fayl_yaz(PRODUCTS_FAYL, prods)

                            orders = fayl_oxu(ORDERS_FAYL)
                            orders.append({
                                "id": yeni_id(),
                                "musteri_id": istifadeci["id"],
                                "mehsullar": sebet["mehsullar"],
                                "cem": cem,
                                "unvan": unvan,
                                "status": "Pending",
                                "tarix": tarix()
                            })
                            fayl_yaz(ORDERS_FAYL, orders)

                            sebet["mehsullar"] = []
                            fayl_yaz(CARTS_FAYL, carts)
                            print("Sifaris yaradildi!")

                    elif c_sec == "4":
                        orders = fayl_oxu(ORDERS_FAYL)
                        for o in orders:
                            if o["musteri_id"] == istifadeci["id"]:
                                print(f"ID: {o['id']} | Cem: {o['cem']} | Status: {o['status']} | Tarix: {o['tarix']}")

                    elif c_sec == "0":
                        break

        elif secim == "0":
            print("Sag olun!")
            break
        else:
            print("Yanlis secim!")


if __name__ == "__main__":
    main()