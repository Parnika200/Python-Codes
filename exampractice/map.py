from functools import reduce

salary=[10000,20000,300000,400000,700000,800000]

bonus=list(map(lambda x:x+x*0.10,salary))
print(bonus)
f=list(filter(lambda x: x>40000,salary))
print(f)
sum=reduce(lambda x,y:x+y,salary)
print(sum)
