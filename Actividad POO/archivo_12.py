class Gato_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, color):
        self.nombre = nombre
        self.color = color

    def maullar(self):
        print(f"El gato {self.nombre} de color {self.color} está maullando.")

    def dormir(self):
        print(f"El gato {self.nombre} de color {self.color} está durmiendo.")

gato1 = Gato_ELKIN_ALEXIS_MORENO_ROJAS("Misu", "Blanco")
gato2 = Gato_ELKIN_ALEXIS_MORENO_ROJAS("Lolo", "Negro")

gato1.maullar()
gato2.dormir()
