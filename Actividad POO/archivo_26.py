class Parque_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, tamaño):
        self.nombre = nombre
        self.tamaño = tamaño

    def abrir(self):
        print(f"El parque {self.nombre} de tamaño {self.tamaño} hectáreas está abierto al público.")

    def cerrar(self):
        print(f"El parque {self.nombre} ha cerrado por el día de hoy.")

parque1 = Parque_ELKIN_ALEXIS_MORENO_ROJAS("Central", 15)
parque2 = Parque_ELKIN_ALEXIS_MORENO_ROJAS("La Esperanza", 8)

parque1.abrir()
parque2.cerrar()

