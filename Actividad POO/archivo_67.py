class PlanetarioVirtual_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_espectadores):
        self.nombre = nombre
        self.num_espectadores = num_espectadores

    def iniciar_sesion(self):
        print(f"El planetario virtual {self.nombre} ha iniciado sesión para {self.num_espectadores} espectadores.")

    def finalizar_sesion(self):
        print(f"El planetario virtual {self.nombre} ha finalizado la sesión.")

planetario1 = PlanetarioVirtual_ELKIN_ALEXIS_MORENO_ROJAS("Cosmos VR", 50)
planetario2 = PlanetarioVirtual_ELKIN_ALEXIS_MORENO_ROJAS("Estrellas 360", 35)

planetario1.iniciar_sesion()
planetario2.finalizar_sesion()

