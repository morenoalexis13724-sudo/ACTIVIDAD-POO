class GaleriaArte_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_obras):
        self.nombre = nombre
        self.num_obras = num_obras

    def abrir_galeria(self):
        print(f"La galería de arte {self.nombre} ha abierto con {self.num_obras} obras.")

    def cerrar_galeria(self):
        print(f"La galería de arte {self.nombre} ha cerrado por hoy.")

galeria1 = GaleriaArte_ELKIN_ALEXIS_MORENO_ROJAS("Arte Vivo", 50)
galeria2 = GaleriaArte_ELKIN_ALEXIS_MORENO_ROJAS("Estilo Moderno", 35)

galeria1.abrir_galeria()
galeria2.cerrar_galeria()

