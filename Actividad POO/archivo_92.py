class ClubLiterario_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_miembros):
        self.nombre = nombre
        self.num_miembros = num_miembros

    def iniciar_reunion(self):
        print(f"El club literario {self.nombre} ha iniciado reunión con {self.num_miembros} miembros.")

    def finalizar_reunion(self):
        print(f"El club literario {self.nombre} ha finalizado la reunión.")

club1 = ClubLiterario_ELKIN_ALEXIS_MORENO_ROJAS("Letras Vivas", 12)
club2 = ClubLiterario_ELKIN_ALEXIS_MORENO_ROJAS("Lectores Apasionados", 15)

club1.iniciar_reunion()
club2.finalizar_reunion()

