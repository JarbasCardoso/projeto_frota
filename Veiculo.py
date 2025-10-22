# Classe Pai / Superclasse
# Representa Conforme enunciado  as características comuns a qualquer veículo 🚗 da frota.

class Veiculo :
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem):
        self.marca = marca
        self.modelo = modelo
        self.ano_fabricacao = ano_fabricacao
        self.chassi = chassi
        self.cor = cor
        self.quilometragem = quilometragem

    def registrar_manutencao(self, tipo, custo):
        # Registra uma manutenção do veiculo  🚗conforme o enunciado
        print(f"[MANUTENÇÃO] {self.modelo} ({self.marca}) - {tipo} custou R$ {custo:.2f}")

    def exibir_informacoes(self, detalhado=False):
        #Retorna as informações do veiculo 🚗 conforme o enunciado 

        if not detalhado:
            return f"{self.marca} {self.modelo} | {self.quilometragem:.1f} km"
        else:
            return f"""
Marca: {self.marca}
Modelo: {self.modelo}
Ano de Fabricação: {self.ano_fabricacao}
Chassi: {self.chassi}
Cor: {self.cor}
Quilometragem: {self.quilometragem:.1f} km
"""
