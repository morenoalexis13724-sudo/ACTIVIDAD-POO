class PlanetarioInteractivo_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_exhibiciones):
        self.nombre = nombre
        self.num_exhibiciones = num_exhibiciones

    def iniciar_exhibicion(self):
        print(f"El planetario interactivo {self.nombre} ha iniciado {self.num_exhibiciones} exhibiciones.")

    def finalizar_exhibicion(self):
        print(f"El planetario interactivo {self.nombre} ha finalizado las exhibiciones.")

planetario1 = PlanetarioInteractivo_ELKIN_ALEXIS_MORENO_ROJAS("Cosmos Interactivo", 5)
planetario2 = PlanetarioInteractivo_ELKIN_ALEXIS_MORENO_ROJAS("Estrellas 3D", 7)

planetario1.iniciar_exhibicion()
planetario2.finalizar_exhibicion()

