from Veiculo import Veiculo

# Classe Filha:🚚 CaminhãoCarga herda de Veiculo
class CaminhaoCarga(Veiculo):
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem,
                 capacidade_toneladas, eixos):
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.capacidade_toneladas = capacidade_toneladas
        self.eixos = eixos

    def registrar_vistoria(self, motivo, multa=0.0):
        # Apenas exibe o motivo e o valor da multa (0 se não houver)
        print(f"[VISTORIA] {self.modelo} ({self.marca}) - Motivo: {motivo} | Multa: R$ {multa:.2f}")

    # Sobrescrita: inclui os atributos adicionais
    def exibir_informacoes(self, detalhado=False):
        if not detalhado:
            return f"{self.marca} {self.modelo} | {self.quilometragem:.1f} km | {self.capacidade_toneladas:.1f} t"
        else:
            base = super().exibir_informacoes(detalhado=True)
            return f"""{base}
Capacidade: {self.capacidade_toneladas:.1f} toneladas
Eixos: {self.eixos}
"""
