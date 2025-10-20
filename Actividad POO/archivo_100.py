class CentroDeIdiomas_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_estudiantes):
        self.nombre = nombre
        self.num_estudiantes = num_estudiantes

    def iniciar_clase(self):
        print(f"El centro de idiomas {self.nombre} ha iniciado clase con {self.num_estudiantes} estudiantes.")

    def finalizar_clase(self):
        print(f"El centro de idiomas {self.nombre} ha finalizado la clase.")

centro1 = CentroDeIdiomas_ELKIN_ALEXIS_MORENO_ROJAS("Lingua Viva", 25)
centro2 = CentroDeIdiomas_ELKIN_ALEXIS_MORENO_ROJAS("Mundo Idiomas", 30)

centro1.iniciar_clase()
centro2.finalizar_clase()

