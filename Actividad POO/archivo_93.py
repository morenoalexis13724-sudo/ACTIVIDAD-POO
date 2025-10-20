class TallerFotografia_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_camaras):
        self.nombre = nombre
        self.num_camaras = num_camaras

    def iniciar_sesion(self):
        print(f"El taller de fotografía {self.nombre} ha iniciado sesión con {self.num_camaras} cámaras.")

    def finalizar_sesion(self):
        print(f"El taller de fotografía {self.nombre} ha finalizado la sesión.")

taller1 = TallerFotografia_ELKIN_ALEXIS_MORENO_ROJAS("Captura Creativa", 5)
taller2 = TallerFotografia_ELKIN_ALEXIS_MORENO_ROJAS("FotoArte", 8)

taller1.iniciar_sesion()
taller2.finalizar_sesion()

