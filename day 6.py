#1. Find the square root of a number using the `math` module.
import math 
a=64
sq=math.sqrt(a)
print(sq)

#2. Generate five random numbers between 1 and 50.
import random
for i in range(5):
    print(random.randint(1,50))

#3. Create your own module with multiplication and division functions.
import day6module 
print(day6module.add(2,5))

#4. Use `random.choice()` to select a random student name.
import random

students = ["Arun", "Kumar", "Ravi", "Priya", "Anu"]

print(random.choice(students))

#5. Print the value of π and Euler's number (`e`) using the `math` module.
import math

print(math.pi)
print(math.e)