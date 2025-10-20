class TallerCeramica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_participantes):
        self.nombre = nombre
        self.num_participantes = num_participantes

    def iniciar_taller(self):
        print(f"El taller de cerámica {self.nombre} ha iniciado con {self.num_participantes} participantes.")

    def finalizar_taller(self):
        print(f"El taller de cerámica {self.nombre} ha finalizado.")

taller1 = TallerCeramica_ELKIN_ALEXIS_MORENO_ROJAS("Manos Creativas", 10)
taller2 = TallerCeramica_ELKIN_ALEXIS_MORENO_ROJAS("Arte en Barro", 12)

taller1.iniciar_taller()
taller2.finalizar_taller()

