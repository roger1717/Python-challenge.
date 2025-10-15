class coche():
    def __init__(self,marca,modelo,color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.enmarcha = False

    def arrancar(self):
        self.enmarcha = True

    def estado(self):
        print("Acelerando")
        if (self.enmarcha):
            return "El coche está en marcha"
        else:
            return "El coche está parado"

mi_coche = coche("Toyota", "Corolla", "Azul")


mi_coche.arrancar()
print(mi_coche.estado())
