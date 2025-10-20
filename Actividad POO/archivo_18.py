class Banco_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, ciudad):
        self.nombre = nombre
        self.ciudad = ciudad

    def abrir_cuenta(self):
        print(f"El banco {self.nombre} en {self.ciudad} ha abierto una nueva cuenta.")

    def cerrar_cuenta(self):
        print(f"El banco {self.nombre} en {self.ciudad} ha cerrado una cuenta.")

banco1 = Banco_ELKIN_ALEXIS_MORENO_ROJAS("Banco Andino", "Bogotá")
banco2 = Banco_ELKIN_ALEXIS_MORENO_ROJAS("Finanzas del Sur", "Medellín")

banco1.abrir_cuenta()
banco2.cerrar_cuenta()

