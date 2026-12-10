import time
import asyncio
from threading import Thread, Lock
from concurrent.futures import ProcessPoolExecutor


class Order:
    def __init__(self, id, price, seconds):
        # TODO: implement this method or function.
        pass


class Restaurant:
    def __init__(self):
        # TODO: implement this method or function.
        pass

    def cook_unsafe(self, order):
        # TODO: implement this method or function.
        pass

    def cook(self, order):
        # TODO: implement this method or function.
        pass

    def sequential(self, orders):
        # TODO: implement this method or function.
        pass

    def one_thread_per_order(self, orders, safe):
        # TODO: implement this method or function.
        pass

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
