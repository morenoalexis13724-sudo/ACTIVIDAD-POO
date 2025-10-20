class BibliotecaComunitaria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_miembros):
        self.nombre = nombre
        self.num_miembros = num_miembros

    def registrar_miembro(self):
        print(f"Se ha registrado un nuevo miembro en la biblioteca {self.nombre}. Total de miembros: {self.num_miembros + 1}")

    def organizar_evento(self):
        print(f"La biblioteca {self.nombre} está organizando un evento para sus miembros.")

biblioteca1 = BibliotecaComunitaria_ELKIN_ALEXIS_MORENO_ROJAS("Lectores Unidos", 120)
biblioteca2 = BibliotecaComunitaria_ELKIN_ALEXIS_MORENO_ROJAS("Amigos del Saber", 85)

biblioteca1.registrar_miembro()
biblioteca2.organizar_evento()

