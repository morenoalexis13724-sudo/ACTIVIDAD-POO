class TallerRobotica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_roboticos):
        self.nombre = nombre
        self.num_roboticos = num_roboticos

    def iniciar_taller(self):
        print(f"El taller de robótica {self.nombre} ha iniciado con {self.num_roboticos} robots.")

    def finalizar_taller(self):
        print(f"El taller de robótica {self.nombre} ha finalizado.")

taller1 = TallerRobotica_ELKIN_ALEXIS_MORENO_ROJAS("RoboLab", 10)
taller2 = TallerRobotica_ELKIN_ALEXIS_MORENO_ROJAS("TechBots", 15)

taller1.iniciar_taller()
taller2.finalizar_taller()

