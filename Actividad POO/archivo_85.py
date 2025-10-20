class MuseoHistoria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_exposiciones):
        self.nombre = nombre
        self.num_exposiciones = num_exposiciones

    def abrir_museo(self):
        print(f"El museo de historia {self.nombre} ha abierto con {self.num_exposiciones} exposiciones.")

    def cerrar_museo(self):
        print(f"El museo de historia {self.nombre} ha cerrado por hoy.")

museo1 = MuseoHistoria_ELKIN_ALEXIS_MORENO_ROJAS("Historia Viva", 7)
museo2 = MuseoHistoria_ELKIN_ALEXIS_MORENO_ROJAS("Cronos", 5)

museo1.abrir_museo()
museo2.cerrar_museo()

