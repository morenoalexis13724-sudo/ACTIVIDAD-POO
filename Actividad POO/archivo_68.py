class Cafeteria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_bebidas):
        self.nombre = nombre
        self.num_bebidas = num_bebidas

    def servir_bebida(self):
        print(f"La cafetería {self.nombre} está sirviendo {self.num_bebidas} tipos de bebidas.")

    def limpiar_cafeteria(self):
        print(f"La cafetería {self.nombre} ha sido limpiada.")

cafeteria1 = Cafeteria_ELKIN_ALEXIS_MORENO_ROJAS("Cafe Aroma", 12)
cafeteria2 = Cafeteria_ELKIN_ALEXIS_MORENO_ROJAS("Expresso Plus", 8)

cafeteria1.servir_bebida()
cafeteria2.limpiar_cafeteria()

