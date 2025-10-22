# 🚗 Sistema de Frota de Veículos — Herança, Polimorfismo e Encapsulamento (Python)

## 🎯 Objetivo
Desenvolver um sistema em **Python** que gerencie diferentes tipos de veículos de uma frota, aplicando os conceitos de **Herança**, **Polimorfismo (simulação de sobrecarga)** e **Encapsulamento**.

---

##  🗼🏢 Estrutura de Classes

### 🚗 Classe Pai — `Veiculo`
Representa um veículo genérico com atributos comuns a todos os tipos.

**Atributos:**
- `marca`
- `modelo`
- `ano_fabricacao`
- `chassi`
- `cor`
- `quilometragem`

**Métodos:**
- `registrar_manutencao(tipo, custo)`
- `exibir_informacoes(detalhado=False)`

---

### 🚗 Subclasse — `CarroPasseio`
Herda de `Veiculo` e adiciona características específicas de carros de passeio.

**Atributos adicionais:**
- `numero_portas`
- `tipo_combustivel`

**Métodos:**
- `calcular_depreciacao(anos_uso, taxa_extra=0.0)` → simula **sobrecarga**
- `exibir_informacoes(detalhado=False)` → sobrescreve o método da classe pai

---

### 🚚 Subclasse — `CaminhaoCarga`
Herda de `Veiculo` e adiciona atributos específicos de caminhões de carga.

**Atributos adicionais:**
- `capacidade_toneladas`
- `eixos`

**Métodos:**
- `registrar_vistoria(motivo, multa=0.0)`
- `exibir_informacoes(detalhado=False)`

---

## 🧠 Conceitos Aplicados

| Conceito | Descrição | Exemplo no Código |
|-----------|------------|------------------|
| **Herança** | Subclasses herdando atributos e métodos da classe `Veiculo` | `class CarroPasseio(Veiculo)` |
| **Polimorfismo** | Métodos com mesmo nome, mas comportamentos diferentes | `exibir_informacoes()` em cada classe |
| **Sobrecarga Simulada** | Parâmetro opcional em `calcular_depreciacao` | `taxa_extra=0.0` |
| **Encapsulamento Simples** | Uso de construtores para inicialização controlada | `__init__()` |

👨‍💻 Autor

Aluno de Jarbas Cardoso Leal Filho
Disciplina Estrutura de Dados em Python
Professor Willian
Desenvolvido para avaliação da disciplina de Programação Orientada a Objetos.
