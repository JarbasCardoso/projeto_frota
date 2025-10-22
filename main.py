from CarroPasseio import CarroPasseio
from CaminhaoCarga import CaminhaoCarga

def main():
    # Cria um Carro de Passeio
    carro = CarroPasseio(
        marca="Toyota",
        modelo="Corolla",
        ano_fabricacao=2019,
        chassi="9BWZZZ377VT004251",
        cor="Prata",
        quilometragem=52300.5,
        numero_portas=4,
        tipo_combustivel="Gasolina"
    )

    # Cria um Caminhão de Carga
    caminhao = CaminhaoCarga(
        marca="Volvo",
        modelo="FH 460",
        ano_fabricacao=2017,
        chassi="8AD12345XYZ987654",
        cor="Branco",
        quilometragem=312000,
        capacidade_toneladas=25.0,
        eixos=6
    )

    print("===== EXIBIÇÃO RESUMIDA =====")
    print(carro.exibir_informacoes(detalhado=False))
    print(caminhao.exibir_informacoes(detalhado=False))

    print("\n===== EXIBIÇÃO DETALHADA =====")
    print(carro.exibir_informacoes(detalhado=True))
    print(caminhao.exibir_informacoes(detalhado=True))

    print("\n===== MANUTENÇÃO / VISTORIA =====")
    carro.registrar_manutencao(tipo="Revisão geral", custo=650.00)
    caminhao.registrar_vistoria(motivo="Tacógrafo fora de especificação", multa=0.0)

    print("\n===== POLIMORFISMO (Simulação de Sobrecarga) =====")
    dep1 = carro.calcular_depreciacao(anos_uso=4)                 # sem taxa_extra
    dep2 = carro.calcular_depreciacao(anos_uso=4, taxa_extra=0.01)  # com taxa_extra
    print(f"Depreciação (4 anos, sem taxa_extra): {dep1*100:.1f}%")
    print(f"Depreciação (4 anos, taxa_extra=0.01): {dep2*100:.1f}%")

if __name__ == "__main__":
    main()
