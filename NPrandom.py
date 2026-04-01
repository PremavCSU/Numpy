#random nbumber generation

import numpy as np

my_random = np.random.rand(5) # generates an array of 5 random numbers between 0 and 1
print(my_random)


my_random2 = np.random.rand(3,4) # generates a 3x4 matrix of random numbers between 0 and 1
print(my_random2)


my_random3 = np.random.randint(1,10,5) # generates an array of 5 random integers between 1 and 10
print(my_random3)


myrandomN = np.random.randn(5) # generates an array of 5 random numbers from a normal distribution
print(myrandomN)

myrandomN2 = np.random.randn(3,4) # generates a 3x4 matrix of random numbers from a normal distribution 
print(myrandomN2) # it will generate negative numbers as well since it is from a normal distribution

my_randomInt = np.random.randint(1,10) # generates a single random integer between 1 and 10
print(my_randomInt)