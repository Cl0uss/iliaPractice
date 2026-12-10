from restaurant import Order, Restaurant, deliver_all, all_branches
import asyncio
import time

if __name__ == '__main__':
    orders = [Order(i, 10 + i, 0.3) for i in range(1, 7)]
    for method in ('sequential', 'concurrent'):
        restaurant = Restaurant()
        start = time.perf_counter()
        getattr(restaurant, method)(orders)
        print(method, restaurant.completed, restaurant.revenue,
              round(time.perf_counter() - start, 2), 'seconds')
    print('Deliveries:', asyncio.run(deliver_all(orders)))
    print('Branch totals:', all_branches([orders[:3], orders[3:]]))
