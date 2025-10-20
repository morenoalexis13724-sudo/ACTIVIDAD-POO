class Cancion_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, titulo, artista):
        self.titulo = titulo
        self.artista = artista

    def reproducir(self):
        print(f"Reproduciendo la canción {self.titulo} de {self.artista}.")

    def pausar(self):
        print(f"La canción {self.titulo} de {self.artista} está en pausa.")

cancion1 = Cancion_ELKIN_ALEXIS_MORENO_ROJAS("Perfect", "Ed Sheeran")
cancion2 = Cancion_ELKIN_ALEXIS_MORENO_ROJAS("Blinding Lights", "The Weeknd")

cancion1.reproducir()
cancion2.pausar()

