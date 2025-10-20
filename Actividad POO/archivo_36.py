class Jardineria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, tipo_planta, cantidad):
        self.tipo_planta = tipo_planta
        self.cantidad = cantidad

    def plantar(self):
        print(f"Se han plantado {self.cantidad} plantas de tipo {self.tipo_planta}.")

    def regar(self):
        print(f"Se están regando {self.cantidad} plantas de tipo {self.tipo_planta}.")

jardin1 = Jardineria_ELKIN_ALEXIS_MORENO_ROJAS("Rosales", 10)
jardin2 = Jardineria_ELKIN_ALEXIS_MORENO_ROJAS("Tulipanes", 15)

jardin1.plantar()
jardin2.regar()

