import time
import asyncio
import threading
from concurrent.futures import ProcessPoolExecutor


class Order:
    def __init__(self, id, price, seconds):
        self.id = id 
        self.price = price
        self.seconds = seconds


class Restaurant:
    def __init__(self):
        self.completed = [] 
        self.pending = []
        self.revenue = 0
        self.lock = threading.Lock()

    def cook_unsafe(self, order):
        time.sleep(order.seconds)
        revenue = order.price 
        time.sleep(0.01) 

        self.revenue += revenue 
        self.revenue += order.price

        self.completed.append(order.id)

    def cook(self, order):
        acquired = self.lock.acquire(blocking=True)
        
        if acquired:
            try:
                time.sleep(order.seconds)
                self.revenue += order.price 
                self.completed.append(order.id)        
            finally:
                self.lock.release()
        else:
            print("Could not acquire lock.")

    def sequential(self, orders):
        for order in orders:
          self.cook(order)

    def one_thread_per_order(self, orders, safe):
        threads = [] 
        
        for order in orders:
            if safe:
                t = threading.Thread(target=self.cook(order))
            else:
                t = threading.Thread(target=self.cook_unsafe(order))

            threads.append(t)
            t.start()    
        
        for thread in threads:
            thread.join()

    def worker(self):
        # TODO: implement this method or function.
        pass

    def concurrent(self, orders, workers=3):
        # TODO: implement this method or function.
        pass


async def deliver(order):
    # TODO: implement this method or function.
    pass


async def deliver_all(orders):
    # TODO: implement this method or function.
    pass


def branch_total(orders):
    # TODO: implement this method or function.
    pass


def all_branches(branches):
    # TODO: implement this method or function.
    pass
