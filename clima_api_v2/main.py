from clima import coletar_previsao

if __name__ == "__main__":
    cidade = input("Digite a cidade (ex: Brasilia, Sao Paulo, Rio de Janeiro): ")
    dados = coletar_previsao(cidade)
    print("\n=== Previsão do Tempo ===")
    for k, v in dados.items():
        print(f"{k}: {v}")
