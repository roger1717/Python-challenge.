# imprime el resultado de x^2 para x en el rango de 0 a n
if __name__ == '__main__':
    n = 5
    
    for x in range(0,n):
        print (x**2)

# imprime el resultado como cadena de caracteres
result = "".join(str(x) for x in range(1,n+1))      # join concatena los elementos de la lista en un solo string
print (result)