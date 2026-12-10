import asyncio
import unittest
from restaurant import Order, Restaurant, deliver, deliver_all, branch_total, all_branches

class RestaurantTests(unittest.TestCase):
    def setUp(self):
        self.orders = [Order(i, i * 10, 0) for i in range(1, 21)]

    def test_cook(self):
        r = Restaurant()
        r.cook(self.orders[0])
        self.assertEqual(r.completed, [1])
        self.assertEqual(r.revenue, 10)

    def test_sequential(self):
        r = Restaurant()
        r.sequential(self.orders)
        self.assertEqual(r.completed, list(range(1, 21)))
        self.assertEqual(r.revenue, 2100)

    def test_concurrent(self):
        r = Restaurant()
        r.concurrent(self.orders, 4)
        self.assertCountEqual(r.completed, range(1, 21))
        self.assertEqual(r.revenue, 2100)

    def test_empty(self):
        r = Restaurant()
        r.concurrent([], 2)
        self.assertEqual(r.completed, [])
        self.assertEqual(r.revenue, 0)

    def test_invalid_workers(self):
        with self.assertRaises(ValueError):
            Restaurant().concurrent(self.orders, 0)

    def test_deliver(self):
        self.assertEqual(asyncio.run(deliver(self.orders[0])), 1)

    def test_deliver_all(self):
        self.assertEqual(asyncio.run(deliver_all(self.orders)), list(range(1, 21)))

    def test_branch_total(self):
        self.assertEqual(branch_total(self.orders), 2100)

    def test_branches(self):
        self.assertEqual(all_branches([self.orders[:2], self.orders[2:]]), [30, 2070])

if __name__ == '__main__':
    unittest.main()
