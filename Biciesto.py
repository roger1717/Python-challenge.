
year = 2100

def is_leap(year):
    leap = False

    if year % 4 == int(0):
        leap = True
    
    if year % 100 == int(0):
        leap = False

    if year % 400 == int(0):
        leap = True

    return leap

print (is_leap(year))


#     tambien se puede hacer de la siguiente manera: invirtieno el orden de las condiciones
def is_leap2(year):
    leap = False

    if year % 400 == int(0):         # comenzamos por la condicion mas restrictiva
        leap = True 
    
    elif year % 100 == int(0):        # luego las menos restrictivas
        leap = False

    elif year % 4 == int(0):          # y por ultimo la menos restrictiva
        leap = True
    
    else:
        leap = False

    return leap

print (is_leap2(year))