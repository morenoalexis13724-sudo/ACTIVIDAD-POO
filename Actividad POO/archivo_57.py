class Circo_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_artistas):
        self.nombre = nombre
        self.num_artistas = num_artistas

    def iniciar_funcion(self):
        print(f"El circo {self.nombre} ha iniciado su función con {self.num_artistas} artistas.")

    def finalizar_funcion(self):
        print(f"El circo {self.nombre} ha finalizado la función.")

circo1 = Circo_ELKIN_ALEXIS_MORENO_ROJAS("Gran Circo Mágico", 25)
circo2 = Circo_ELKIN_ALEXIS_MORENO_ROJAS("Circo Estrella", 18)

circo1.iniciar_funcion()
circo2.finalizar_funcion()

