class CineVirtual_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_peliculas):
        self.nombre = nombre
        self.num_peliculas = num_peliculas

    def reproducir_pelicula(self):
        print(f"El cine virtual {self.nombre} está reproduciendo una de sus {self.num_peliculas} películas.")

    def detener_pelicula(self):
        print(f"El cine virtual {self.nombre} ha detenido la reproducción de la película.")

cine1 = CineVirtual_ELKIN_ALEXIS_MORENO_ROJAS("CineStream", 50)
cine2 = CineVirtual_ELKIN_ALEXIS_MORENO_ROJAS("MovieVR", 35)

cine1.reproducir_pelicula()
cine2.detener_pelicula()

