class Teatro_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad

    def iniciar_funcion(self):
        print(f"El teatro {self.nombre} ha iniciado una función para {self.capacidad} espectadores.")

    def finalizar_funcion(self):
        print(f"El teatro {self.nombre} ha finalizado la función.")

teatro1 = Teatro_ELKIN_ALEXIS_MORENO_ROJAS("Colón", 1200)
teatro2 = Teatro_ELKIN_ALEXIS_MORENO_ROJAS("La Scala", 2000)

teatro1.iniciar_funcion()
teatro2.finalizar_funcion()

