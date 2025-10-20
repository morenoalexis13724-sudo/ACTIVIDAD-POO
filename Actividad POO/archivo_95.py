class ClubDeTeatro_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_actores):
        self.nombre = nombre
        self.num_actores = num_actores

    def iniciar_funcion(self):
        print(f"El club de teatro {self.nombre} ha iniciado la función con {self.num_actores} actores.")

    def finalizar_funcion(self):
        print(f"El club de teatro {self.nombre} ha finalizado la función.")

club1 = ClubDeTeatro_ELKIN_ALEXIS_MORENO_ROJAS("Escena Viva", 12)
club2 = ClubDeTeatro_ELKIN_ALEXIS_MORENO_ROJAS("Teatro Creativo", 15)

club1.iniciar_funcion()
club2.finalizar_funcion()

