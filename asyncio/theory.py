from random import randint
import time
import asyncio

def odds(start, stop):
    for odd in range(start, stop + 1, 2):
        yield odd

def randn():
    time.sleep(3)
    return randint(1, 10)

def main():
    odds1 = [ odd for odd in odds(3, 15)]
    odds2 = tuple(odds(21, 29))
    print(odds1, odds2)

if __name__=="__main__":
    main()

# ipython -i theory.py
# %time [randn() for _ in range(3)]