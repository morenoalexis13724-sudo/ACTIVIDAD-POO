class CentroDeportivo_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_canchas):
        self.nombre = nombre
        self.num_canchas = num_canchas

    def abrir_centro(self):
        print(f"El centro deportivo {self.nombre} ha abierto con {self.num_canchas} canchas disponibles.")

    def cerrar_centro(self):
        print(f"El centro deportivo {self.nombre} ha cerrado sus instalaciones.")

centro1 = CentroDeportivo_ELKIN_ALEXIS_MORENO_ROJAS("Fitness Center", 5)
centro2 = CentroDeportivo_ELKIN_ALEXIS_MORENO_ROJAS("Deportes Plus", 3)

centro1.abrir_centro()
centro2.cerrar_centro()

