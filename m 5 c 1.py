print("hello world")

import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

print(arr1 + arr2)

menu = np.array(['cheese', 'bbq', 'veg', 'spicy'])
print(menu)

prices_np = np.array([100, 200, 150, 222])
prices = prices_np * 0.8
print(prices)

empty_table = np.zeros((2,3))
print(empty_table)

full_table = np.ones((3,3))
print(full_table)

bbq_boxes = np.full((2,3), 'bbq')
print(bbq_boxes)

kids_order = np.random.randint(1, 8, (2,3))
print(kids_order)

surpise_topping = np.random.rand(2,3)
print(surpise_topping)

signature_prizzas = np.identity(4)
print(signature_prizzas)

delivery_time = np.arange(0, 70, 15)
print(delivery_time) 

cooking_shifts = np.linspace(0, 7, 5)
print(cooking_shifts)

orders = np.array(['cheese', 'veg', 'spicy', 'bby'])
print(orders[2])

print(orders[1:3])

orders = np.array([
    ['cheese', 'veg', 'veg'], 
    ['spicy', 'bby', 'spicy']
    ])
print(orders[1, 0])

print(orders[:, 0])

print(orders[:, 1])

print(orders[0, :])

print(orders[0, 1:3])

print(orders[:, 1:3])

sales = np.array([2000, 1500, 8000, 3500])
print("Max sales index", np.argmax(sales))
print("Max sales index", np.max(sales))
print("Max sales index", np.argmin(sales))

