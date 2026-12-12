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
    def __init__(self, numero_voo, origem, destino, passageiros, capacidade):
        self.numero_voo = numero_voo
        self.origem = origem
        self.destino = destino
        self.passageiros = passageiros
        self.capacidade = capacidade

    def __str__(self):
        return f"Número do Voo: {self.numero_voo}, Origem: {self.origem}, Destino: {self.destino}, Passageiros: {[str(p) for p in self.passageiros]}"

    def assentos_disponiveis(self):
        return self.capacidade - len(self.passageiros)

    def adicionar_passageiro(self, passageiro):
        if len(self.passageiros) >= self.capacidade:
            raise ValueError("Não é possível adicionar mais passageiros, voo lotado.")
        self.passageiros.append(passageiro)
        return True

# Só roda se você executar o funcoes.py diretamente
if __name__ == "__main__":
    p1 = Passageiro("João", "123.456.789-00", True)
    p2 = Passageiro("Maria", "987.654.321-00", False)
    p3 = Passageiro("Carlos", "456.789.123-00", True)
    p4 = Passageiro("Ana", "321.654.987-00", False)
    p5 = Passageiro("Pedro", "654.321.987-00", True)

    voo1 = Voo("1234", "Goiânia", "São Paulo", [p1, p2, p3], 100)
    print(voo1)
    print(f"Assentos disponíveis: {voo1.assentos_disponiveis()}")

