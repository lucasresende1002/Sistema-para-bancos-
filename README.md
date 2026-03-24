# 🏦 Sistema Bancário em Python (POO)

Este projeto é uma implementação de um sistema bancário simples utilizando **Programação Orientada a Objetos (POO)** em Python, seguindo um modelo baseado em diagrama UML.

---

## 📌 Objetivo

Refatorar um sistema bancário que utilizava dicionários para armazenar dados, passando a utilizar **classes e objetos**, tornando o código mais organizado, reutilizável e escalável.

---

## 🧠 Conceitos aplicados

* Programação Orientada a Objetos (POO)
* Herança
* Polimorfismo
* Classes abstratas (interface)
* Encapsulamento
* Organização baseada em UML

---

## 🏗️ Estrutura do sistema

O sistema é composto pelas seguintes classes:

### 👤 Cliente

* Responsável por gerenciar contas e realizar transações

### 🧍 PessoaFisica

* Herda de Cliente
* Adiciona:

  * Nome
  * CPF
  * Data de nascimento

### 💳 Conta

* Representa uma conta bancária
* Atributos:

  * Saldo
  * Número
  * Agência
  * Cliente
  * Histórico

### 💰 ContaCorrente

* Herda de Conta
* Possui:

  * Limite de saque
  * Limite diário de saques

### 📜 Historico

* Armazena todas as transações realizadas

### 🔁 Transacao (Interface)

* Define o método:

  * `registrar(conta)`

### ➕ Deposito

* Implementa Transacao

### ➖ Saque

* Implementa Transacao

---

## ⚙️ Funcionalidades

* Criar cliente
* Criar conta
* Realizar depósitos
* Realizar saques
* Controle de limite de saque
* Registro de histórico de transações
* Consulta de saldo

---

## 🚀 Como executar o projeto

### 1. Pré-requisitos

* Python instalado (versão 3.x)
* VS Code ou outro editor

---

### 2. Clonar ou criar o projeto

```bash
git clone <seu-repositorio>
cd nome-do-projeto
```

Ou apenas crie um arquivo:

```bash
main.py
```

---

### 3. Executar

No terminal:

```bash
python main.py
```

ou:

```bash
python3 main.py
```

---

## 🧪 Exemplo de uso

```python
cliente = PessoaFisica(
    nome="Lucas",
    data_nascimento="01-01-2000",
    cpf="12345678900",
    endereco="Aracaju"
)

conta = ContaCorrente.nova_conta(cliente, 1)
cliente.adicionar_conta(conta)

cliente.realizar_transacao(conta, Deposito(1000))
cliente.realizar_transacao(conta, Saque(200))

print(conta.saldo_atual())  # Saída: 800.0
```

---

## 📂 Estrutura sugerida

```
banco-python/
│
├── main.py
├── models/
│   ├── cliente.py
│   ├── conta.py
│   ├── historico.py
│   └── transacao.py
```

---

## 🔮 Melhorias futuras

* Interface de linha de comando (CLI)
* Persistência de dados (SQLite ou arquivo JSON)
* API REST (Flask ou Spring Boot)
* Validação de CPF
* Interface web

---

## 👨‍💻 Autor

Desenvolvido por Lucas Resende para fins de estudo e prática de POO em Python.
