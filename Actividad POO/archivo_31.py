class Planeta_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, diametro):
        self.nombre = nombre
        self.diametro = diametro

    def girar(self):
        print(f"El planeta {self.nombre} está girando sobre su eje.")

    def orbitar(self):
        print(f"El planeta {self.nombre} está orbitando alrededor del sol.")

planeta1 = Planeta_ELKIN_ALEXIS_MORENO_ROJAS("Marte", 6779)
planeta2 = Planeta_ELKIN_ALEXIS_MORENO_ROJAS("Venus", 12104)

planeta1.girar()
planeta2.orbitar()

