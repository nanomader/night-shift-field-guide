"""A small model of the ordering website. A paid order stands for a payment."""

from dataclasses import dataclass


@dataclass
class Pizza:
    name: str
    available: bool = True


@dataclass(frozen=True)
class Order:
    number: int
    pizzas: tuple


def menu_lines(menu):
    return [pizza.name for pizza in menu.values()]


def add_to_basket(menu, basket, name):
    if name not in menu:
        raise ValueError("Unknown pizza")
    basket.append(name)


def checkout(menu, basket, paid_orders):
    if not basket or any(name not in menu for name in basket):
        raise ValueError("Choose pizzas from the menu")
    order = Order(len(paid_orders) + 1, tuple(basket))
    paid_orders.append(order)
    return order


def kitchen_slip(order):
    return "\n".join(order.pizzas)
