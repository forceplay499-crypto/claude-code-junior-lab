"""Учебный расчёт заказа. Все суммы заданы в копейках."""

import argparse
import json

FREE_DELIVERY_FROM = 500_000
DELIVERY_FEE = 50_000


def order_breakdown(subtotal: int) -> dict[str, int]:
    """Вернуть сумму товаров, стоимость доставки и итог заказа."""
    if subtotal < 0:
        raise ValueError("Сумма товаров не может быть отрицательной")
    if subtotal == 0:
        delivery = 0
    else:
        delivery = 0 if subtotal >= FREE_DELIVERY_FROM else DELIVERY_FEE
    return {"subtotal": subtotal, "delivery": delivery, "total": subtotal + delivery}


def order_total(subtotal: int) -> int:
    """Вернуть итоговую сумму заказа с доставкой."""
    return order_breakdown(subtotal)["total"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("subtotal", type=int, help="Сумма товаров в копейках")
    args = parser.parse_args()
    print(json.dumps(order_breakdown(args.subtotal)))
