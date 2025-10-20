class TallerArte_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_participantes):
        self.nombre = nombre
        self.num_participantes = num_participantes

    def iniciar_taller(self):
        print(f"El taller de arte {self.nombre} ha iniciado con {self.num_participantes} participantes.")

    def finalizar_taller(self):
        print(f"El taller de arte {self.nombre} ha finalizado.")

taller1 = TallerArte_ELKIN_ALEXIS_MORENO_ROJAS("Pinceles Creativos", 15)
taller2 = TallerArte_ELKIN_ALEXIS_MORENO_ROJAS("Arte en Acción", 20)

taller1.iniciar_taller()
taller2.finalizar_taller()

