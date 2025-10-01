


class orchids:

    def __init__(self):
        self.orchidgenus = input("Genus of orchid: ")
        self.orchidspecies = input("Specie of orchid: ")
        self.size = int(input("size of plant in inches: "))

    def __str__(self):
        return f"{self.orchidgenus}, {self.orchidspecies}, {self.size}"