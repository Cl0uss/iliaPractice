import time
import asyncio
from restaurant import Order, Restaurant, deliver_all, all_branches


def main():
    orders = [Order(1, 10, 0.3), Order(2, 20, 0.3),
              Order(3, 15, 0.3), Order(4, 25, 0.3),
              Order(5, 12, 0.3), Order(6, 18, 0.3)]
    for mode in ["sequential", "unsafe", "safe", "pool"]:
        restaurant = Restaurant()
        start = time.perf_counter()
        if mode == "sequential":
            restaurant.sequential(orders)
        elif mode == "unsafe":
            restaurant.one_thread_per_order(orders, False)
        elif mode == "safe":
            restaurant.one_thread_per_order(orders, True)
        else:
            restaurant.concurrent(orders, 3)
        print(mode, sorted(restaurant.completed), restaurant.revenue,
              round(time.perf_counter() - start, 2), "seconds")
    print("Deliveries:", asyncio.run(deliver_all(orders)))
    print("Branch totals:", all_branches([orders[:3], orders[3:]]))


if __name__ == "__main__":
    main()
