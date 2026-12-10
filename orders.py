import json
from typing import Literal
from pydantic import BaseModel, ValidationError, Field


class Item(BaseModel):
    name: str
    price: float = Field(gt=0)
    qty: int = Field(ge=1)


class Order(BaseModel):
    id: int
    customer: str
    status: Literal["pending", "shipped", "delivered"]
    items: list[Item]


def order_total(order: Order) -> float:
    total = 0
    for item in order.items:
        total += item.price * item.qty
    return total


def main() -> None:
    with open("orders.json") as f:
        raw_orders = json.load(f)

    good: list[Order] = []
    for raw in raw_orders:
        try:
            order = Order(**raw)
            good.append(order)
        except ValidationError as e:
            print(f"Order {raw.get('id')} is invalid:")
            print(e)

    for order in good:
        print(f"Order {order.id}: {order_total(order)}")
    grand = sum(order_total(order) for order in good)
    print("Grand total:", grand)


if __name__ == "__main__":
    main()