class Investigacion_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, tema, investigador):
        self.tema = tema
        self.investigador = investigador

    def iniciar_estudio(self):
        print(f"El investigador {self.investigador} ha iniciado un estudio sobre {self.tema}.")

    def publicar_resultados(self):
        print(f"El investigador {self.investigador} ha publicado los resultados del estudio sobre {self.tema}.")

invest1 = Investigacion_ELKIN_ALEXIS_MORENO_ROJAS("Cambio Climático", "Dra. Pérez")
invest2 = Investigacion_ELKIN_ALEXIS_MORENO_ROJAS("Energías Renovables", "Ing. Gómez")

invest1.iniciar_estudio()
invest2.publicar_resultados()

