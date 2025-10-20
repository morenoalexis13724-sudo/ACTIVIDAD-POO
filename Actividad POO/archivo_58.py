class Feria_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_puestos):
        self.nombre = nombre
        self.num_puestos = num_puestos

    def abrir_feria(self):
        print(f"La feria {self.nombre} ha abierto con {self.num_puestos} puestos.")

    def cerrar_feria(self):
        print(f"La feria {self.nombre} ha cerrado por hoy.")

feria1 = Feria_ELKIN_ALEXIS_MORENO_ROJAS("Feria del Libro", 20)
feria2 = Feria_ELKIN_ALEXIS_MORENO_ROJAS("Feria Artesanal", 15)

feria1.abrir_feria()
feria2.cerrar_feria()

