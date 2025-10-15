
"""
# verificacion de acceso
Edad_usuario = int(input("introduce tu edad   = "))

if  Edad_usuario <= 0:
    print("la edad no puede ser negativa")
elif Edad_usuario <18:          # 0< ignora numeros negativos
    print ("no puedes pasar")
elif Edad_usuario >=45:
    print ("no puedes pasar estas muy mayor")
else: 
    print ("acceso correcto")

"""
import math
import os
import random
import re
import sys


n = int(input("introduce un numero  = "))

if n %2 != 0:
    print ("Weird")   # imprime raro si el numero es impar
    
elif n%2 == 0:
    if n>=2 and n<=5:
        print ("Not Weird") # imprime no raro si el numero es par y entre 2 y 5
        
    elif n>=6 and n<=20:
        print ("Weird") # imprime raro si el numero es par y entre 6 y 20
    else:
        print("Not Weird")