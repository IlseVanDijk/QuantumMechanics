import numpy as np
import math as math

hbar = 1
m = 1

N = 201 #discretization points
a = 0.1 #deiscretization steps
L = 20 #length
V = 0 #potential energy

t = 1/(2*hbar*m*a**2) #kinetic energy

for i in range(N):
    for j in range(N):
        if i == j:
            print("hi")