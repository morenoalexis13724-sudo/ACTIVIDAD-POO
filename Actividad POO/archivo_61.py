class Planetario_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, capacidad_asistentes):
        self.nombre = nombre
        self.capacidad_asistentes = capacidad_asistentes

    def iniciar_funcion(self):
        print(f"El planetario {self.nombre} ha iniciado una función para {self.capacidad_asistentes} asistentes.")

    def finalizar_funcion(self):
        print(f"El planetario {self.nombre} ha finalizado la función.")

planetario1 = Planetario_ELKIN_ALEXIS_MORENO_ROJAS("Cosmos", 100)
planetario2 = Planetario_ELKIN_ALEXIS_MORENO_ROJAS("Estrellas", 150)

planetario1.iniciar_funcion()
planetario2.finalizar_funcion()

