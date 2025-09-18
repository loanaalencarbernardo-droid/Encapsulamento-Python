class Usuario:
    def __init__(self, email, senha_inicial):
        self.email = email
        self.__senha = None
        self.senha = senha_inicial   # usa o setter para validar logo na criação

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, senha_nova):
        if len(senha_nova) >= 6:
            self.__senha = senha_nova
        else:
            print("Senha inválida: precisa ter no mínimo 6 caracteres.")

    def conferir_senha(self, tentativa):
        return tentativa == self.__senha


# Testes
usuario_a = Usuario("mariana.souza@example.com", "abc123")
print(usuario_a.conferir_senha("abc123"))   # True
print(usuario_a.conferir_senha("outraSenha"))  # False

usuario_a.senha = "novaSenha123"   # troca válida
print(usuario_a.conferir_senha("novaSenha123"))  # True

usuario_a.senha = "123"   # senha curta, inválida
