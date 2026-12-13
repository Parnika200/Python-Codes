import numpy as np

a = np.array([10, 20, 30])
b = np.array([2, 5, 10])


print(np.add(a, b))
print(np.subtract(a, b))
print(np.multiply(a, b))
print(np.divide(a, b))
print(np.floor_divide(a, b))
print(np.mod(a, b))
print(np.power(a, b))

print(np.greater(a,25))
print(np.less(a,20))
print(np.equal(a,20))
print(a>25)
print(a[(a>10) & (a<20)])
print(a[a>10])

print(np.all(a>20)) # true if all elements satisfy condition
print(np.any(a>20)) # true if any one 

b=np.array([30,40,20,10,33,44,22])
print(b[(b>20) & (b<40)])

#Find sales that are either below 2000 or above 7000.
sales = np.array([1000, 5000, 7000, 2000, 9000])
print(sales[(sales<2000) | (sales>7000)])

#Check whether all employees earn at least 10000.
salary = np.array([15000, 25000, 40000, 10000, 50000])
print(np.all(sales>10000))

#Check whether any product is out of stock.
stock = np.array([0, 10, 5, 0, 20, 15])
print(np.any(stock==0))

#Find elements that are greater than 15 and divisible by 5.
a = np.array([10, 15, 20, 25, 30, 35, 40])
print(a[(a>15) & (a%5==0)])


mm=np.random.randint(1,20,size=(3,3))
print(mm)

nn = np.array([10, 20, 30])

b = nn.copy()
c = nn.view()

print(np.shares_memory(nn, b))
print(np.shares_memory(nn, c))


h=np.array([10,20,30,40,np.nan])
g=np.array([40,50,60,60])
print(np.array_equal(h,g))
print(np.isnan(h))