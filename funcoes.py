class Passageiro:
    def __init__(self, nome, cpf, bagagem_despachada):
        self.nome = nome
        self.cpf = cpf
        self.bagagem_despachada = bagagem_despachada

    def __str__(self):
        if self.bagagem_despachada:
            bagagem_status = "Sim"
        else:
            bagagem_status = "Não"
        return f"Nome: {self.nome}, CPF: {self.cpf}, Bagagem Despachada: {bagagem_status}"

class Voo:
    def __init__(self, numero_voo, origem, destino, passageiros):
        self.numero_voo = numero_voo
        self.origem = origem
        self.destino = destino
        self.passageiros = passageiros

    def __str__(self):
        return f"Número do Voo: {self.numero_voo}, Origem: {self.origem}, Destino: {self.destino}, Passageiros: {[str(p) for p in self.passageiros]}"

# Criando os passageiros
p1 = Passageiro("João", "123.456.789-00", True)
p2 = Passageiro("Maria", "987.654.321-00", False)
p3 = Passageiro("Carlos", "456.789.123-00", True)
p4 = Passageiro("Ana", "321.654.987-00", False)
p5 = Passageiro("Pedro", "654.321.987-00", True)

# Criando um voo usando os seus passageiros e exibindo no terminal
voo1 = Voo("1234", "Goiânia", "São Paulo", [p1, p2, p3])
print(voo1)
