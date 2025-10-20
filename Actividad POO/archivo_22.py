class Musica_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, genero, artista):
        self.genero = genero
        self.artista = artista

    def reproducir(self):
        print(f"Reproduciendo música del género {self.genero} del artista {self.artista}.")

    def pausar(self):
        print(f"La música de {self.artista} ha sido pausada.")

musica1 = Musica_ELKIN_ALEXIS_MORENO_ROJAS("Rock", "Queen")
musica2 = Musica_ELKIN_ALEXIS_MORENO_ROJAS("Pop", "Shakira")

musica1.reproducir()
musica2.pausar()

