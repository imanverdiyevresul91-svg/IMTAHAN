class Product:
    def __init__(self, product_id, name, description, price, stock, category_id, is_active=True, created_at="", updated_at=""):
        self.id = product_id
        self.name = name
        self.description = description
        self.__price = price
        self.__stock = stock
        self.category_id = category_id
        self.is_active = is_active
        self.created_at = created_at
        self.updated_at = updated_at

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Qiymet menfi ve ya 0 ola bilmez.")
        self.__price = value

    @property
    def stock(self):
        return self.__stock

    @stock.setter
    def stock(self, value):
        if value < 0:
            raise ValueError("Stok menfi ola bilmez.")
        self.__stock = value

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.__price,
            "stock": self.__stock,
            "category_id": self.category_id,
            "is_active": self.is_active,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }