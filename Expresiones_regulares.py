
import os 
import re

cadena = " vamos a aprender sobre expresiones regulares python. python lenguaje de programacion"

textobuscar = "aprender"

if re.search(textobuscar,cadena)is not None:       # metodo search busca el texto en la cadena y devuelve un objeto match si lo encuentra
    print ("El texto", textobuscar, "se encuentra en la cadena")
else:
    print ("El texto", textobuscar, "no se encuentra en la cadena")

textoencontrado = re.search(textobuscar,cadena)
print("la palabra encontrada comienza desde el caracter",textoencontrado.start()) # metodo start se usa para conocer donde inicia
print ("y termina en ",textoencontrado.end())
print (textoencontrado.span())

texto2buscar = "python"
textoencontrado2 = re.findall(texto2buscar,cadena) # se usa para buscar mas de una palabra o caracter dentro del txt
print (textoencontrado2)

lista_nombres = ['ana gomez', 
'maria martin',
'sandra lopez', 
'santiago martin',
'ALEJANDRO','CAMILO',"juan:1","ernesto.2"]

for elemento in lista_nombres: 
    if re.findall('^sandra',elemento):       # ^ indica en el inicio 
        print (elemento)
print ("x"*10)

for elemento in lista_nombres: 
    if re.findall('martin$',elemento):       # $ indica en el final
        print (elemento)
print ("x"*10)

for elemento in lista_nombres: 
    if re.findall('[o-t$A-C]',elemento):       # busqueda de rango entre las letras o y t y de la A a la C, 
        print (elemento)
print ("x"*10)

for elemento in lista_nombres: 
    if re.findall('[.:]',elemento):       # busqueda de . y : 
        print (elemento)
print ("x"*10)

busca = "sandra"
encontrado = False
for nombre in lista_nombres:
    if re.match(busca, nombre, re.IGNORECASE) is not None:  # IGNORECASE NO distingue entre mayúsculas y minúsculas
        print(f"se ha encontrado el nombre {busca}")
        encontrado = True
        break

if not encontrado:
    print("no se ha encontrado el nombre")
print ("x"*10)


numero = "100,000,000.000"
regex_pattern = r"[,.]"	# buscamos elementos separados por , y . 
print("\n".join(re.split(regex_pattern,numero))) # convierte en una cadena separada el resultado