import unittest

from shop import Pizza, add_to_basket, checkout, kitchen_slip, menu_lines


class ShopTest(unittest.TestCase):
    def setUp(self):
        self.menu = {name: Pizza(name) for name in ("Cheese", "Mushroom")}
        self.basket = []
        self.paid_orders = []

    def test_customer_can_order_an_available_pizza(self):
        self.assertIn("Cheese", menu_lines(self.menu))
        add_to_basket(self.menu, self.basket, "Cheese")
        order = checkout(self.menu, self.basket, self.paid_orders)
        self.assertEqual(self.paid_orders, [order])
        self.assertEqual(order.pizzas, ("Cheese",))

    def test_paid_order_and_slip_keep_their_items(self):
        add_to_basket(self.menu, self.basket, "Mushroom")
        order = checkout(self.menu, self.basket, self.paid_orders)
        original_slip = kitchen_slip(order)
        self.menu["Mushroom"].available = False
        self.basket.clear()
        self.assertEqual(order.pizzas, ("Mushroom",))
        self.assertIn("Mushroom", original_slip)
        self.assertEqual(kitchen_slip(order), original_slip)

    def test_empty_basket_creates_no_paid_order(self):
        with self.assertRaises(ValueError):
            checkout(self.menu, self.basket, self.paid_orders)
        self.assertEqual(self.paid_orders, [])
