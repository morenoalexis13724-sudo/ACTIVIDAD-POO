class Revista_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, titulo, numero):
        self.titulo = titulo
        self.numero = numero

    def publicar(self):
        print(f"La revista {self.titulo} número {self.numero} ha sido publicada.")

    def archivar(self):
        print(f"La revista {self.titulo} número {self.numero} ha sido archivada.")

revista1 = Revista_ELKIN_ALEXIS_MORENO_ROJAS("Ciencia Hoy", 45)
revista2 = Revista_ELKIN_ALEXIS_MORENO_ROJAS("Arte y Cultura", 12)

revista1.publicar()
revista2.archivar()

