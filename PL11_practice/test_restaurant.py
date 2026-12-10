import unittest
import asyncio
from restaurant import Order, Restaurant, deliver, deliver_all, branch_total, all_branches


class RestaurantTests(unittest.TestCase):
    def orders(self):
        return [Order(1, 10, 0.01), Order(2, 20, 0.01), Order(3, 30, 0.01)]

    def check_completed(self, r):
        self.assertEqual(sorted(r.completed), [1, 2, 3])
        self.assertEqual(r.revenue, 60)

    def test_order(self):
        o = Order(7, 25, 0.2)
        self.assertEqual((o.id, o.price, o.seconds), (7, 25, 0.2))

    def test_initial_state(self):
        r = Restaurant()
        self.assertEqual((r.completed, r.revenue, r.pending), ([], 0, []))
        self.assertTrue(r.lock.acquire(False))
        r.lock.release()

    def test_cook(self):
        r = Restaurant()
        r.cook(Order(1, 10, 0))
        self.assertEqual((r.completed, r.revenue), ([1], 10))

    def test_unsafe_single(self):
        r = Restaurant()
        r.cook_unsafe(Order(1, 10, 0))
        self.assertEqual((r.completed, r.revenue), ([1], 10))

    def test_sequential(self):
        r = Restaurant()
        r.sequential(self.orders())
        self.check_completed(r)
        self.assertEqual(r.completed, [1, 2, 3])

    def test_threads_safe(self):
        r = Restaurant()
        r.one_thread_per_order(self.orders(), True)
        self.check_completed(r)

    def test_threads_unsafe(self):
        r = Restaurant()
        r.one_thread_per_order(self.orders(), False)
        self.assertEqual(sorted(r.completed), [1, 2, 3])

    def test_worker(self):
        r = Restaurant()
        r.pending = self.orders()
        r.worker()
        self.check_completed(r)
        self.assertEqual(r.pending, [])

    def test_pool(self):
        for workers in [1, 2, 5]:
            r = Restaurant()
            r.concurrent(self.orders(), workers)
            self.check_completed(r)
            self.assertEqual(r.pending, [])

    def test_empty(self):
        r = Restaurant()
        r.concurrent([], 3)
        self.assertEqual((r.completed, r.revenue), ([], 0))

    def test_invalid_workers(self):
        with self.assertRaises(ValueError):
            Restaurant().concurrent([], 0)

    def test_deliver(self):
        self.assertEqual(asyncio.run(deliver(Order(8, 10, 0))), 8)

    def test_deliver_all(self):
        self.assertEqual(asyncio.run(deliver_all(self.orders())), [1, 2, 3])
        self.assertEqual(asyncio.run(deliver_all([])), [])

    def test_branch_total(self):
        self.assertEqual(branch_total(self.orders()), 60)
        self.assertEqual(branch_total([]), 0)

    def test_all_branches(self):
        self.assertEqual(all_branches([self.orders(), [], [Order(4, 5, 0)]]), [60, 0, 5])


if __name__ == "__main__":
    unittest.main()
