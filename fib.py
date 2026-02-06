#fib.py

#Imports
from functools import lru_cache
import time
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


#Timer Decorator, both calls timer and function and also formats print statements
def timer(func):
    def wrapper(n: int):
        start = time.perf_counter()
        result = func(n)
        fibo_n.append(n)
        end = time.perf_counter()
        print(f"Finished in {end - start:.8f}s: f({n}) - > {result}")
        times.append(end-start)
        return result
    return wrapper

#Fibbonacci Sequence Function 
@lru_cache
@timer
def fib(n: int) -> int:
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    a,b = 0,1
    for i in range(2, n+1):
        a,b = b, a+b
    return b

#Y axis list to keep track of
fibo_n = []
#X axis list to keep track of
times = []

#Running the fibbonaci and plotting points
for i in range(0,110,1):
    fib(i)

#Formatting the graph
plt.figure(figsize=(6, 4))
#Plots the x and Y
plt.plot(fibo_n, times, linewidth=2)
#X and Y labels
plt.xlabel("n")
plt.ylabel("Time (seconds)")
#Title of graph
plt.title("Fib.py runtime (n = 1–100)")
# X-axis ticks every 10
plt.xticks(range(0, 101, 10))
#Limits on X and Y
plt.ylim(0,0.000016)
plt.xlim(0,100)

#Showing graph
plt.show()


#residual test cases below. I would usually delete but 
#I am unsure if its needed for this assignment

#print(fib(98))
#print(fib(99))

if __name__ == "__main__":
    fib(100)

