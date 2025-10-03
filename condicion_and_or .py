from _typeshed import SupportsAllComparisons


distancia_escuela = int(input("introduce la distancia a la escuela  = "))
numero_hermanos = int(input("intruduce el numero de hermanos   = "))
salario_familiar = int(input("introduce salario familiar"))

if distancia_escuela>40 and numero_hermanos>2 and salario_familiar<1000000: # condicion and es estricta para todas las variables
                                                                      # condicion or permite que almenos una de ellas se cumpla
    print("tienes derecho a una beca")
else:
    print("no tienes derecho a una beca ")
"""
# condicion or permite que almenos una de ellas se cumpla en este caso la condicion salario si la cumple entonces es aprobado
if distancia_escuela>40 and numero_hermanos>2 or salario_familiar<1000000

"""