class MuseoCiencia_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, exposiciones):
        self.nombre = nombre
        self.exposiciones = exposiciones

    def abrir_museo(self):
        print(f"El museo {self.nombre} ha abierto {self.exposiciones} exposiciones al público.")

    def cerrar_museo(self):
        print(f"El museo {self.nombre} ha cerrado todas sus exposiciones.")

museo1 = MuseoCiencia_ELKIN_ALEXIS_MORENO_ROJAS("Ciencia Viva", 5)
museo2 = MuseoCiencia_ELKIN_ALEXIS_MORENO_ROJAS("TechLab", 3)

museo1.abrir_museo()
museo2.cerrar_museo()

