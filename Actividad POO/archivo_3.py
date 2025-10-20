class Animal_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def comer(self):
        print(f"El {self.especie} llamado {self.nombre} está comiendo.")

    def dormir(self):
        print(f"El {self.especie} llamado {self.nombre} está durmiendo.")

animal1 = Animal_ELKIN_ALEXIS_MORENO_ROJAS("Max", "perro")
animal2 = Animal_ELKIN_ALEXIS_MORENO_ROJAS("Luna", "gato")

animal1.comer()
animal2.dormir()

