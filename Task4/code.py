import math
import numpy as np
from numpy import sin, cos, tan, log, log10    # etc, etc.

a = float(input("a"))
b = float(input("b"))
n = 1000


fun = input("Enter a function f(x)=")

x = (np.linspace(a,b,n))

def intergal(fun,a,b,n):
    x = eval(fun)
    
    
    
    k = (b-a)*np.mean(x)
    return(k)

k = intergal(fun,a,b,n)
print(k)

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
