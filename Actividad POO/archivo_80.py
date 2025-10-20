class ClubDeportivo_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_miembros):
        self.nombre = nombre
        self.num_miembros = num_miembros

    def iniciar_entrenamiento(self):
        print(f"El club deportivo {self.nombre} ha iniciado entrenamiento con {self.num_miembros} miembros.")

    def finalizar_entrenamiento(self):
        print(f"El club deportivo {self.nombre} ha finalizado el entrenamiento.")

club1 = ClubDeportivo_ELKIN_ALEXIS_MORENO_ROJAS("Fitness Club", 25)
club2 = ClubDeportivo_ELKIN_ALEXIS_MORENO_ROJAS("Atletas Unidos", 30)

club1.iniciar_entrenamiento()
club2.finalizar_entrenamiento()

