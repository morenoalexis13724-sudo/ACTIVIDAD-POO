class Pelicula_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, titulo, director):
        self.titulo = titulo
        self.director = director

    def reproducir(self):
        print(f"La película '{self.titulo}' dirigida por {self.director} está en reproducción.")

    def detener(self):
        print(f"La película '{self.titulo}' dirigida por {self.director} se ha detenido.")

pelicula1 = Pelicula_ELKIN_ALEXIS_MORENO_ROJAS("Avatar", "James Cameron")
pelicula2 = Pelicula_ELKIN_ALEXIS_MORENO_ROJAS("Titanic", "James Cameron")

pelicula1.reproducir()
pelicula2.detener()

