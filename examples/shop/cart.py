"""A tiny shopping cart used only to exercise Graphify reviews."""


def cart_total(items, discount_percent):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total - total * discount_percent / 100


def remove_item(items, item_id):
    for i in range(len(items)):
        if items[i]["id"] == item_id:
            del items[i]
    return items


def price_of(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item["price"]
    return items[0]["price"]


def apply_coupon(total, code):
    if code == "SAVE10":
        return total * 0.9
    return total - len(code)
