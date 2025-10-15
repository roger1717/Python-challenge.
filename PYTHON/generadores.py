"""
def generar_pares (limites):
    num = 0 
    mi_lista = []

    while num < limites: 
        mi_lista.append(num*2)
        num +=1
    return mi_lista

print (generar_pares(10))
"""

# yield cumple con ayudar a mejorar y disminuir la cantidad de espacio en memoria 
def generar_par(rango):
    num = 0
    while num < rango:
        yield num *2             # yield construye un objeto iterable
        num += 1 

valores_generados = (generar_par(10))            # creamos la variable objeto valores_generados

print (next(valores_generados))      # next va a mostrar el primer valor guardado en la variable
print (next(valores_generados))      # muestra el segundo valor guardado 