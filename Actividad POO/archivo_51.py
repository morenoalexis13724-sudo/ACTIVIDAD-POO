class Granja_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, tipo_cultivo):
        self.nombre = nombre
        self.tipo_cultivo = tipo_cultivo

    def sembrar(self):
        print(f"La granja {self.nombre} está sembrando {self.tipo_cultivo}.")

    def cosechar(self):
        print(f"La granja {self.nombre} ha cosechado {self.tipo_cultivo}.")

granja1 = Granja_ELKIN_ALEXIS_MORENO_ROJAS("El Trigal", "trigo")
granja2 = Granja_ELKIN_ALEXIS_MORENO_ROJAS("Frutales del Valle", "manzanas")

granja1.sembrar()
granja2.cosechar()

