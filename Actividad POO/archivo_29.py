class Museo_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo

    def abrir_exposicion(self):
        print(f"El museo {self.nombre} ha abierto una exposición de {self.tipo}.")

    def cerrar_exposicion(self):
        print(f"El museo {self.nombre} ha cerrado la exposición de {self.tipo}.")

museo1 = Museo_ELKIN_ALEXIS_MORENO_ROJAS("Museo del Oro", "Arqueología")
museo2 = Museo_ELKIN_ALEXIS_MORENO_ROJAS("Galería Moderna", "Arte Contemporáneo")

museo1.abrir_exposicion()
museo2.cerrar_exposicion()

