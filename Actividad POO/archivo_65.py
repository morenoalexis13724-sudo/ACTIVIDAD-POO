class Heladeria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, sabores):
        self.nombre = nombre
        self.sabores = sabores

    def servir_helado(self):
        print(f"La heladería {self.nombre} está sirviendo {self.sabores} sabores de helado.")

    def limpiar_local(self):
        print(f"La heladería {self.nombre} ha limpiado el local.")

heladeria1 = Heladeria_ELKIN_ALEXIS_MORENO_ROJAS("Dulce Frío", 10)
heladeria2 = Heladeria_ELKIN_ALEXIS_MORENO_ROJAS("Frosty", 8)

heladeria1.servir_helado()
heladeria2.limpiar_local()

