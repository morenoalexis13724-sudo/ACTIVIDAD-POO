class EscuelaMusical_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_estudiantes):
        self.nombre = nombre
        self.num_estudiantes = num_estudiantes

    def iniciar_clase(self):
        print(f"La escuela musical {self.nombre} ha iniciado clase con {self.num_estudiantes} estudiantes.")

    def finalizar_clase(self):
        print(f"La escuela musical {self.nombre} ha finalizado la clase.")

escuela1 = EscuelaMusical_ELKIN_ALEXIS_MORENO_ROJAS("Notas y Ritmos", 25)
escuela2 = EscuelaMusical_ELKIN_ALEXIS_MORENO_ROJAS("Melodía Viva", 30)

escuela1.iniciar_clase()
escuela2.finalizar_clase()

