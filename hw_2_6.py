"""
Напишіть програму, яка запитує користувача радіус круга і виводить
його площу. Формула площі круга: S= 𝜋𝑟 2 .
"""

import math

r = float(input("Enter radius of a circle: "))
print("Area of a circle: ", math.pi * r ** 2)
