class EstudioDanza_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_bailarines):
        self.nombre = nombre
        self.num_bailarines = num_bailarines

    def iniciar_clase(self):
        print(f"El estudio de danza {self.nombre} ha iniciado clase con {self.num_bailarines} bailarines.")

    def finalizar_clase(self):
        print(f"El estudio de danza {self.nombre} ha finalizado la clase.")

estudio1 = EstudioDanza_ELKIN_ALEXIS_MORENO_ROJAS("Danza Viva", 15)
estudio2 = EstudioDanza_ELKIN_ALEXIS_MORENO_ROJAS("Ritmo y Arte", 20)

estudio1.iniciar_clase()
estudio2.finalizar_clase()

