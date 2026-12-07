class OrderItem:
    def __init__(self, product_id, product_name, unit_price, quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.subtotal = unit_price * quantity

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "product_name": self.product_name,
            "unit_price": self.unit_price,
            "quantity": self.quantity,
            "subtotal": self.subtotal
        }

class Order:
    def __init__(self, order_id, customer_id, items, total_price, order_date, status="Pending", shipping_address="Baku"):
        self.id = order_id
        self.customer_id = customer_id
        self.items = items
        self.total_price = total_price
        self.order_date = order_date
        self.status = status
        self.shipping_address = shipping_address

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "items": [item.to_dict() for item in self.items],
            "total_price": self.total_price,
            "order_date": self.order_date,
            "status": self.status,
            "shipping_address": self.shipping_address
        }