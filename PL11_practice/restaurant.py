from dataclasses import dataclass
from queue import Queue
from threading import Thread, Lock
from concurrent.futures import ProcessPoolExecutor
import asyncio
import time

@dataclass(frozen=True)
class Order:
    id: int
    price: int
    seconds: float

class Restaurant:
    def __init__(self):
        self.completed = []
        self.revenue = 0
        self.lock = Lock()

    def cook(self, order):
        # TODO 1: simulate cooking, then update statistics under the lock.
        raise NotImplementedError

    def sequential(self, orders):
        # TODO 2: cook each order in sequence.
        raise NotImplementedError

    def worker(self, queue):
        # TODO 3: take orders until None; call task_done for every item.
        raise NotImplementedError

    def concurrent(self, orders, workers=3):
        # TODO 4: validate workers, fill queue, start and join workers.
        raise NotImplementedError

async def deliver(order):
    # TODO 5: wait asynchronously for order.seconds and return order.id.
    raise NotImplementedError

async def deliver_all(orders):
    # TODO 6: run deliveries concurrently, return IDs in input order.
    raise NotImplementedError

def branch_total(orders):
    # TODO 7: return sum of order prices for one branch.
    raise NotImplementedError

def all_branches(branches):
    # TODO 8: use a process pool to calculate each branch total.
    raise NotImplementedError
