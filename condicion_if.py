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
