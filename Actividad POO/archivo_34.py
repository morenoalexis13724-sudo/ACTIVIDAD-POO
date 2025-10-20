class Estadio_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad

    def abrir_evento(self):
        print(f"El estadio {self.nombre} ha abierto un evento para {self.capacidad} personas.")

    def cerrar_evento(self):
        print(f"El estadio {self.nombre} ha cerrado el evento.")

estadio1 = Estadio_ELKIN_ALEXIS_MORENO_ROJAS("Libertadores", 40000)
estadio2 = Estadio_ELKIN_ALEXIS_MORENO_ROJAS("Metropolitano", 35000)

estadio1.abrir_evento()
estadio2.cerrar_evento()

