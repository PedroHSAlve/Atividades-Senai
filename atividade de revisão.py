import math


class Circulo:

    def __init__(self, raio):
        if raio <= 0:
            raise ValueError("O raio deve ser um valor maior que zero.")
        self.raio = raio

    def calcular_area(self):
        return math.pi * (self.raio**2)

    def calcular_perimetro(self):
        return 2 * math.pi * self.raio

    def exibir(self):
        area = self.calcular_area()
        perimetro = self.calcular_perimetro()

        print("--- Dados do Círculo ---")
        print(f"Raio: {self.raio:.2f}")
        print(f"Área: {area:.2f}")
        print(f"Perímetro: {perimetro:.2f}")


# Exemplo de uso:
c1 = Circulo(5)
c1.exibir()