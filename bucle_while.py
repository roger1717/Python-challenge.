
edad = int(input("introduce tu edad  =  "))

while edad<0:
    print("edad no valida")
    edad=int(input("introduce la edad nuevamente en numeros positivos"))

print("edad del aspirante"+ (" ")+ str(edad))