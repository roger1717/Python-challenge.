# Ejercicio sencillo para hallar el resultado elevado al cuadrado de un numero. 
n = 5

for x in range (0,n):
    print(x**2)

    
"""
mi_email = input("introduce el email    = ")
contador = 0

if "@" in mi_email: 
    contador +=1
if "." in mi_email:
    contador +=1
if "com" in mi_email:
    contador +=1
# la variable contador comienza en 0, 
# la condicion 1 es @ entonces contador valdra 1
# la condicion 2 es . entonces contador valdra 2
# la condicion 3 es com entonces contador valdra 3. 

# podemos especificar cuantas condiciones quiere que cumpla nuestro correo. 
if contador == 3: 
    print ("el correo es aceptado")

else: 
    print ("el correo no es valido")

"""
for letra in "python":
    if letra == "h":  
        continue         # se usa para que salte la siguiente condicion es decir el print
        print ("estas viendo la letra  = " + letra)


palabra = ("hola me llamo roger")     #conteo de palabras sin contar los espacios
contador = 0 
for i in palabra:
    if i == " ":
        continue
    contador +=1 
print (contador)

"""
# conteo de 3 en 3 con blucles for
for i in range (5,30,3):    # cuenta desde el 5 hata el 30 de 3 en 3    (acendente)
    print (f"valor de la viariable{i}")   

for i in range(30,5,-2):     #decendente
    print(f"valor de la variable {i}")


"""