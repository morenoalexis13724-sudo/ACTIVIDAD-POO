class Escuela_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, nivel):
        self.nombre = nombre
        self.nivel = nivel

    def iniciar_clases(self):
        print(f"La escuela {self.nombre} de nivel {self.nivel} ha iniciado clases.")

    def finalizar_clases(self):
        print(f"La escuela {self.nombre} ha finalizado la jornada escolar.")

escuela1 = Escuela_ELKIN_ALEXIS_MORENO_ROJAS("San José", "Primaria")
escuela2 = Escuela_ELKIN_ALEXIS_MORENO_ROJAS("El Progreso", "Secundaria")

escuela1.iniciar_clases()
escuela2.finalizar_clases()

