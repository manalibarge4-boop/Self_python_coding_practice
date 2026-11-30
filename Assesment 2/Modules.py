"""
import math

print(math.sqrt(25))
print(math.ceil(4.3))
print(math.floor(4.8))
"""
"""
import math as m

print(m.sqrt(25))
print(m.ceil(4.3))
print(m.floor(4.8))
"""
"""
#Random module

import random
number = random.randint(1, 10)
print("random numbers:",number)
"""
"""
import random
number = random.random()
print("Random number:", number)
"""
"""
import random

fruits = ["Apple", "Mango", "Banana", "Orange", "Grapes"]
result = random.choice(fruits)
print("Random fruit:", result)
"""
"""
#datetime module

import datetime
today = datetime.date.today()
print("Today's date is:", today)
"""
"""
import datetime
now = datetime.datetime.now()
print("Current date and time:", now)
"""
#display only the year, month and day
import datetime
today = datetime.date.today()
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)
