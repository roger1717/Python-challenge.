"""
def funcion_decoradora(funcion_parametro):
    def funcion_interior():
        # añadimos las acciones que decoran 
        print ("vamos a realizar un calculo")
        funcion_parametro()                   # funcion parametro recibe el decorado
        print ("hemos terminado el calculo")
        print ("*"*10)
        
    return funcion_interior


@funcion_decoradora
def suma():
    print (14 + 3)

@funcion_decoradora
def resta(): 
    print (14 - 3)

suma()
resta()
"""

def funcion_decoradora(funcion_parametro):
    def funcion_interior(*args, **kwargs):
        # añadimos las acciones que decoran 
        print ("vamos a realizar un calculo")
        funcion_parametro(*args, **kwargs)                   # funcion parametro recibe el decorado
        print ("hemos terminado el calculo")           #kwargs recibe clave/valor
        print ("*"*10)
        
    return funcion_interior


@funcion_decoradora
def suma(num1,num2,num3):
    print (num1+num2+num3)

@funcion_decoradora
def resta(num1,num2,num3): 
    print (num1-num2-num3)

def potencia(base,exponente): # funcion para hallar la potencia de dos numeros
    print(f"la potencia es igual a {pow(base,exponente)}")


suma(12,12,5)
resta(50,6,4)
potencia(base=5,exponente=3) # en este caso lleva una clave/valor por lo que requiere kwards
