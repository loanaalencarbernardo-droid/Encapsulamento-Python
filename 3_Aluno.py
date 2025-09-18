class Aluno:
    def __init__(self, nome, nota_inicial):
        self.nome = nome               # atributo público
        self.__nota = None             # atributo privado
        self.nota = nota_inicial       # usa o setter já na criação

    @property
    def nota(self):
        return self.__nota

    @nota.setter
    def nota(self, valor):
        if 0 <= valor <= 10:
            self.__nota = valor
        else:
            print("Erro: a nota deve estar entre 0 e 10.")

# Testando
aluno1 = Aluno("Mariana", 6)
print(f"Nota de {aluno1.nome}: {aluno1.nota}")

aluno1.nota = 10
print(f"Nova nota de {aluno1.nome}: {aluno1.nota}")

aluno1.nota = -3   # tentativa inválida
print(f"Nota final de {aluno1.nome}: {aluno1.nota}")
