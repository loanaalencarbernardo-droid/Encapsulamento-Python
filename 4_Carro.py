class Carro:
    def __init__(self, nome_modelo, velocidade_inicial=0):
        self.nome_modelo = nome_modelo
        self.__velocidade = velocidade_inicial

    def acelerar(self, ganho):
        self.__velocidade += ganho
        return f"Velocidade atual do {self.nome_modelo}: {self.__velocidade} km/h"

    def frear(self, reducao):
        self.__velocidade -= reducao
        if self.__velocidade < 0:
            self.__velocidade = 0
        return f"Velocidade atual do {self.nome_modelo}: {self.__velocidade} km/h"


# Testando a classe
meu_carro = Carro("Corolla")

print(meu_carro.acelerar(15))
print(meu_carro.acelerar(20))
print(meu_carro.acelerar(10))
print(meu_carro.frear(5))
print(meu_carro.frear(40))
