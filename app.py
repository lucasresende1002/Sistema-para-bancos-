from abc import ABC, abstractmethod
from datetime import datetime

# ================= TRANSACAO =================
class Transacao(ABC):
    @abstractmethod
    def registrar(self, conta):
        pass


# ================= DEPOSITO =================
class Deposito(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        if conta.depositar(self.valor):
            conta.historico.adicionar_transacao(self)


# ================= SAQUE =================
class Saque(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        if conta.sacar(self.valor):
            conta.historico.adicionar_transacao(self)


# ================= HISTORICO =================
class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append({
            "tipo": transacao.__class__.__name__,
            "valor": transacao.valor,
            "data": datetime.now()
        })


# ================= CONTA =================
class Conta:
    def __init__(self, numero, cliente):
        self.saldo = 0.0
        self.numero = numero
        self.agencia = "0001"
        self.cliente = cliente
        self.historico = Historico()

    def saldo_atual(self):
        return self.saldo

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente.")
            return False

        if valor <= 0:
            print("Valor inválido.")
            return False

        self.saldo -= valor
        return True

    def depositar(self, valor):
        if valor <= 0:
            print("Valor inválido.")
            return False

        self.saldo += valor
        return True


# ================= CONTA CORRENTE =================
class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques

    def sacar(self, valor):
        numero_saques = len([
            t for t in self.historico.transacoes
            if t["tipo"] == "Saque"
        ])

        if valor > self.limite:
            print("Excede o limite por saque.")
            return False

        if numero_saques >= self.limite_saques:
            print("Limite de saques atingido.")
            return False

        return super().sacar(valor)


# ================= CLIENTE =================
class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


# ================= PESSOA FISICA =================
class PessoaFisica(Cliente):
    def __init__(self, nome, data_nascimento, cpf, endereco):
        super().__init__(endereco)
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.cpf = cpf


cliente = PessoaFisica(
    nome="Lucas",
    data_nascimento="01-01-2000",
    cpf="12345678900",
    endereco="Aracaju"
)

conta = ContaCorrente.nova_conta(cliente, 1)
cliente.adicionar_conta(conta)

deposito = Deposito(1000)
cliente.realizar_transacao(conta, deposito)

saque = Saque(200)
cliente.realizar_transacao(conta, saque)

print(conta.saldo_atual())
print(conta.historico.transacoes)
