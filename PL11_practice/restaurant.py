import time
import asyncio
from threading import Thread, Lock
from concurrent.futures import ProcessPoolExecutor


class Order:
    def __init__(self, id, price, seconds):
        self.id = id
        self.price = price
        self.seconds = seconds


class Restaurant:
    def __init__(self):
        self.completed = []
        self.revenue = 0
        self.lock = Lock()
        self.pending = []

    def cook_unsafe(self, order):
        time.sleep(order.seconds)
        old = self.revenue
        time.sleep(0.01)
        self.revenue = old + order.price
        self.completed.append(order.id)

    def cook(self, order):
        time.sleep(order.seconds)
        self.lock.acquire()
        self.revenue += order.price
        self.completed.append(order.id)
        self.lock.release()

    def sequential(self, orders):
        for order in orders:
            self.cook(order)

    def one_thread_per_order(self, orders, safe):
        threads = []
        for order in orders:
            if safe:
                t = Thread(target=self.cook, args=(order,))
            else:
                t = Thread(target=self.cook_unsafe, args=(order,))
            threads.append(t)
            t.start()
        for t in threads:
            t.join()

    def worker(self):
        while True:
            self.lock.acquire()
            if len(self.pending) == 0:
                self.lock.release()
                return
            order = self.pending.pop(0)
            self.lock.release()
            self.cook(order)

    def concurrent(self, orders, workers=3):
        if workers < 1:
            raise ValueError("At least one worker is required")
        self.pending = []
        for order in orders:
            self.pending.append(order)
        threads = []
        for i in range(workers):
            t = Thread(target=self.worker)
            threads.append(t)
            t.start()
        for t in threads:
            t.join()


async def deliver(order):
    await asyncio.sleep(order.seconds)
    return order.id


async def deliver_all(orders):
    tasks = []
    for order in orders:
        tasks.append(deliver(order))
    results = await asyncio.gather(*tasks)
    return list(results)


def branch_total(orders):
    total = 0
    for order in orders:
        total += order.price
    return total


def all_branches(branches):
    with ProcessPoolExecutor() as pool:
        results = pool.map(branch_total, branches)
        return list(results)