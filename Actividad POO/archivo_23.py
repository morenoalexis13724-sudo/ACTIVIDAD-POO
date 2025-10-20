class Deporte_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, jugadores):
        self.nombre = nombre
        self.jugadores = jugadores

    def iniciar_partido(self):
        print(f"Ha comenzado un partido de {self.nombre} con {self.jugadores} jugadores.")

    def finalizar_partido(self):
        print(f"El partido de {self.nombre} ha finalizado exitosamente.")

deporte1 = Deporte_ELKIN_ALEXIS_MORENO_ROJAS("Fútbol", 22)
deporte2 = Deporte_ELKIN_ALEXIS_MORENO_ROJAS("Baloncesto", 10)

deporte1.iniciar_partido()
deporte2.finalizar_partido()

