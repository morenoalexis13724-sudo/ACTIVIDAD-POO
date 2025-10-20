class ClubDeLectura_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_miembros):
        self.nombre = nombre
        self.num_miembros = num_miembros

    def iniciar_reunion(self):
        print(f"El club de lectura {self.nombre} ha iniciado una reunión con {self.num_miembros} miembros.")

    def finalizar_reunion(self):
        print(f"El club de lectura {self.nombre} ha finalizado la reunión.")

club1 = ClubDeLectura_ELKIN_ALEXIS_MORENO_ROJAS("Lectores Apasionados", 12)
club2 = ClubDeLectura_ELKIN_ALEXIS_MORENO_ROJAS("Páginas Vivas", 8)

club1.iniciar_reunion()
club2.finalizar_reunion()

