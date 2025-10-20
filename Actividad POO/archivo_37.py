class Fabrica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, producto):
        self.nombre = nombre
        self.producto = producto

    def producir(self):
        print(f"La fábrica {self.nombre} está produciendo {self.producto}.")

    def detener_produccion(self):
        print(f"La fábrica {self.nombre} ha detenido la producción de {self.producto}.")

fabrica1 = Fabrica_ELKIN_ALEXIS_MORENO_ROJAS("Industrias ABC", "zapatos")
fabrica2 = Fabrica_ELKIN_ALEXIS_MORENO_ROJAS("Textiles XYZ", "camisetas")

fabrica1.producir()
fabrica2.detener_produccion()

