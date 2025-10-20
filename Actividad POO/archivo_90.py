class EstadioDeportivo_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad

    def abrir_estadio(self):
        print(f"El estadio {self.nombre} ha abierto con capacidad para {self.capacidad} espectadores.")

    def cerrar_estadio(self):
        print(f"El estadio {self.nombre} ha cerrado sus puertas.")

estadio1 = EstadioDeportivo_ELKIN_ALEXIS_MORENO_ROJAS("Arena Total", 50000)
estadio2 = EstadioDeportivo_ELKIN_ALEXIS_MORENO_ROJAS("Estadio Central", 35000)

estadio1.abrir_estadio()
estadio2.cerrar_estadio()

