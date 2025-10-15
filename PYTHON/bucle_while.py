# while indica que no se sabe el numero de veces que se va a repetir 
# se repetira hasta que cumpla cierta condicion

edad = int(input("introduce tu edad  =  "))

while edad<0 or edad>90:
    print("edad no valida")
    edad=int(input("introduce la edad nuevamente en numeros positivos  = "))

print("edad del aspirante"+ (" ")+ str(edad))


