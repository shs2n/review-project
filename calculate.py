# Модуль расчёта скидки (пример для code-review)

DISCOUNT_VIP = 0.8
DISCOUNT_NEW = 0.95


def calculate_discount(price, customer_type):
    if price < 0:
        raise ValueError("price cannot be negative")
    if customer_type == "vip":
        return price * DISCOUNT_VIP
    elif customer_type == "new":
        return price * DISCOUNT_NEW
    return price