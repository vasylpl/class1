print("Test spusteni")

class Car:
    def __init__(self, znacka: str, rok: int, model: str, barva: str, typ_prevodovky: str, cena: float):
        self.znacka = znacka
        self.rok = rok
        self.model = model
        self.barva = barva
        self.typ_prevodovky = typ_prevodovky
        self.cena = cena

    def cena_bez_dph(self):
        return self.cena / 1.21

    def Vypis(self):
        return f"""--- Auto ---
Značka: {self.znacka}
Rok výroby: {self.rok}
Model: {self.model}
Barva: {self.barva}
Typ převodovky: {self.typ_prevodovky}
Cena bez DPH: {self.cena_bez_dph():.2f} Kč
"""

auta = [
    Car("Audi", 1999, "A4", "stříbrná", "Manuální", 45000),
    Car("Škoda", 2014, "Superb II", "Bílá", "Manuální", 31000),
    Car("BMW", 2020, "X5", "Černá", "Automatická", 1200000),
    Car("Ford", 2018, "Focus", "Modrá", "Manuální", 250000),
    Car("Volkswagen", 2017, "Golf", "Červená", "Automatická", 320000),
    Car("Peugeot", 2015, "308", "Bílá", "Manuální", 180000),
    Car("Renault", 2016, "Clio", "Žlutá", "Manuální", 150000),
    Car("Toyota", 2019, "Corolla", "Stříbrná", "Automatická", 400000),
    Car("Honda", 2013, "Civic", "Zelená", "Manuální", 120000),
    Car("Mazda", 2021, "CX-5", "Modrá", "Automatická", 650000),
    Car("Hyundai", 2022, "Tucson", "Bílá", "Automatická", 700000),
    Car("Kia", 2018, "Ceed", "Šedá", "Manuální", 210000)
]

for auto in auta:
    print(auto.Vypis())