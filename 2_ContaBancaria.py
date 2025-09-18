class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular  # atributo público
        self.__saldo = saldo_inicial  # atributo privado

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            return f"Depósito realizado com sucesso. Novo saldo: {self.__saldo}"
        else:
            return "Erro: o valor para depósito deve ser positivo."

    def sacar(self, valor):
        if valor <= self.__saldo:
            self.__saldo -= valor
            return f"Saque de {valor} realizado. Saldo atual: {self.__saldo}"
        else:
            return "Operação negada: saldo insuficiente."

    def ver_saldo(self):
        return f"Saldo disponível: {self.__saldo}"


# Teste da classe
conta = ContaBancaria("Ana", 1500)

print(conta.ver_saldo())       # mostra o saldo inicial
print(conta.depositar(350))    # depósito válido
print(conta.sacar(1200))       # saque dentro do limite
print(conta.sacar(1000))       # saque maior que o saldo
