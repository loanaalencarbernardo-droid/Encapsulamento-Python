class Produto:
    def __init__(self, descricao, valor):  # Construtor
        self.descricao = descricao
        self.__valor = valor

    # Getter
    def obter_valor(self):
        if self.__valor < 0:
            return "Valor inválido. Não pode ser negativo."
        return self.__valor

    # Setter
    def atualizar_valor(self, novo_valor):
        if novo_valor < 0:
            return "Valor inválido. Não pode ser negativo."
        self.__valor = novo_valor
        return self.__valor


# Exemplo de uso
item = Produto("Caderno", 15.90)

print(item.obter_valor())        # Valor inicial
print(item.atualizar_valor(22))  # Atualização válida
print(item.obter_valor())        # Exibe novo valor
print(item.atualizar_valor(-8))  # Tentativa inválida
