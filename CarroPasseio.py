from Veiculo import Veiculo

# Classe Filha: herda de Veiculo 🚗
class CarroPasseio(Veiculo):
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem,
                 numero_portas, tipo_combustivel):
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.numero_portas = numero_portas
        self.tipo_combustivel = tipo_combustivel

    #Novo método específico da classe CarroPasseio🚙
    def calcular_depreciacao(self, anos_uso, taxa_extra=0.0):
        """
        Retorna a depreciação acumulada (0 a 1) com base em:
        - 5% ao ano (0.05)
        - Somando (taxa_extra * anos_uso)
        Ex.: anos_uso=4 e taxa_extra=0.01 => 4 * (0.05 + 0.01) = 0.24 (24%)
        """
        if anos_uso < 0:
            return 0.0
        if taxa_extra < 0:
            taxa_extra = 0.0
        taxa_anual = 0.05 + taxa_extra
        depreciacao = anos_uso * taxa_anual
        if depreciacao > 1.0:
            depreciacao = 1.0
        return depreciacao

    # Sobrescrita: inclui os atributos adicionais
    def exibir_informacoes(self, detalhado=False):
        if not detalhado:
            return f"{self.marca} {self.modelo} | {self.quilometragem:.1f} km | {self.numero_portas} portas"
        else:
            base = super().exibir_informacoes(detalhado=True)
            return f"""{base}
Nº de portas: {self.numero_portas}
Combustível: {self.tipo_combustivel}
"""
