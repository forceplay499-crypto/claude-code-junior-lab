"""Учебный расчёт заказа. Все суммы заданы в копейках."""

import argparse
import json

FREE_DELIVERY_FROM = 500_000
DELIVERY_FEE = 50_000


def order_total(subtotal: int) -> int:
    """Вернуть итоговую сумму заказа с доставкой."""
    if subtotal < 0:
        raise ValueError("Сумма товаров не может быть отрицательной")
    if subtotal == 0:
        return 0
    delivery = 0 if subtotal >= FREE_DELIVERY_FROM else DELIVERY_FEE
    return subtotal + delivery


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("subtotal", type=int, help="Сумма товаров в копейках")
    args = parser.parse_args()
    print(json.dumps({"subtotal": args.subtotal, "total": order_total(args.subtotal)}))
