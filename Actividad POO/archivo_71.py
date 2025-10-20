class PlanetarioEducativo_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, nivel_educativo):
        self.nombre = nombre
        self.nivel_educativo = nivel_educativo

    def iniciar_sesion(self):
        print(f"El planetario educativo {self.nombre} ha iniciado sesión para nivel {self.nivel_educativo}.")

    def finalizar_sesion(self):
        print(f"El planetario educativo {self.nombre} ha finalizado la sesión para nivel {self.nivel_educativo}.")

planetario1 = PlanetarioEducativo_ELKIN_ALEXIS_MORENO_ROJAS("AstroEdu", "Primaria")
planetario2 = PlanetarioEducativo_ELKIN_ALEXIS_MORENO_ROJAS("Estrellas Kids", "Secundaria")

planetario1.iniciar_sesion()
planetario2.finalizar_sesion()

