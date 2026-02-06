# Assignment-1-Python-Refresher

Part 1:

Requirements below:

The method echo() has two input parameters: text is a string which represents what you yelled at a mountain; repetitions is an integer which represents the number of times that the mountain echoes your voice.
The method echo() returns a string which represents the echoed sound with fading effect. A couple of example outputs are as follows.
```console
$ python echo.py
   Yell something at a mountain: Helloooo
   ooo
   oo
   o
   .
   $ python echo.py
   Yell something at a mountain: echo 123
   123
   23
   3
   .
```

My solution
```python
def echo(text: str, repetitions: int = 3) -> str:
    count = 3
    for i in range(repetitions):
        text = text[-count:]
        count= count-1
        print(text)
    return "."
    
if __name__ == "__main__":
    text = input("Yell something at a mountain: ")
    print(echo(text))
```
Part 2:

Requirements:
Create a Python script file named as fib.py. The fib.py file contains a method to calculate Fibonacci sequence. The method signature should follow the code snippet below.
```python
#fib.py
@lru_cache
@timer
def fib(n:int) -> int:
    ...

if __name__ == "__main__":
    fib(100)
```
The method fib() will compute the nth Fibonacci number in a recursive manner. The calculation time will increase tremendously by increasing the value of n.

You also need to implement a timer decorator to check the execution time. In the end, the output should be something similar to the following:

```console
Finished in 0.00000070s: f(1) -> 1
    Finished in 0.00000130s: f(0) -> 0
    Finished in 0.00045070s: f(2) -> 1
    Finished in 0.00050900s: f(3) -> 2
    Finished in 0.00063150s: f(4) -> 3
    Finished in 0.00069030s: f(5) -> 5
    ... # omitted for simplicity
    Finished in 0.00819690s: f(98) -> 135301852344706746049
    Finished in 0.00825210s: f(99) -> 218922995834555169026
    Finished in 0.00831470s: f(100) -> 354224848179261915075
```
You can take the timing for each execution and plot them in a graph. In the graph, x-axis represents the n in Fibonacci number calculation, and y-axis represents the time in seconds.

My solution:
```python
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

```
Console Result:
```Console
Finished in 0.00000200s: f(0) - > 0
Finished in 0.00000350s: f(1) - > 1
Finished in 0.00000430s: f(2) - > 1
Finished in 0.00000400s: f(3) - > 2
Finished in 0.00000210s: f(4) - > 3
Finished in 0.00000270s: f(5) - > 5
Finished in 0.00000350s: f(6) - > 8
Finished in 0.00000530s: f(7) - > 13
...
...
...
Finished in 0.00000650s: f(91) - > 4660046610375530309
Finished in 0.00001430s: f(92) - > 7540113804746346429
Finished in 0.00000950s: f(93) - > 12200160415121876738
Finished in 0.00001180s: f(94) - > 19740274219868223167
Finished in 0.00001080s: f(95) - > 31940434634990099905
Finished in 0.00000980s: f(96) - > 51680708854858323072
Finished in 0.00001050s: f(97) - > 83621143489848422977
Finished in 0.00001000s: f(98) - > 135301852344706746049
Finished in 0.00001100s: f(99) - > 218922995834555169026
Finished in 0.00001020s: f(100) - > 354224848179261915075
```
Graph:
<img width="600" height="400" alt="Figure_3" src="https://github.com/user-attachments/assets/4974a5ce-0963-4e68-8647-01ba54a0123c" />

