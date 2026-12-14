import numpy as np

sales = np.array([
    [100, 200, 150, 300],#day
    [120, 180, 170, 250],
    [90, 220, 160, 280]
])

"""
1. Calculate the total sales for each day.
2. Calculate the total sales for each product.
3. Find the product with the highest total sales.
4. Find the day with the highest total sales.
5. Increase every product's sales by 10%.
6. Find all sales values greater than 200.
7. Calculate cumulative sales for each product across the days.
8. Find the average daily sales for each product.
9. Use np.clip() to restrict sales values between 100 and 250.
"""
print("total sales of each day",np.sum(sales,axis=1))
print("total sales of prod",np.sum(sales,axis=0))
s=np.sum(sales,axis=0)
print("prod with highest sales",np.max(s))
d=np.sum(sales,axis=1)
print("day with highest sales",np.max(d))
print("10% increase",sales*1.10)
print("> 200",sales[sales>200])
print("cumsum of prod",np.cumsum(sales,axis=0))
print("avg sales",np.mean(sales,axis=0))
print("clipped", np.clip(sales, 100, 250))