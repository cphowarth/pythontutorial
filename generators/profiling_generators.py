import sys

# List comprehension pull all values into a list immediately
nums_squared_lc = [i ** 2 for i in range(10000)]
sys.getsizeof(nums_squared_lc)
print(sys.getsizeof(nums_squared_lc))

# Generator only pulls in one value at a time as needed, but records where in the loop 
# it is up to for the next time it is called
nums_squared_gc = (i ** 2 for i in range(10000))
sys.getsizeof(nums_squared_gc)
print(sys.getsizeof(nums_squared_gc))