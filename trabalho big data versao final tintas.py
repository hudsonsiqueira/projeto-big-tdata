import pandas as pd
import os

ARQUIVO = "estoque.csv"



def inicializar_arquivo():
    dados_iniciais = [
        {"Produto": "tinta azul", "Categoria": "pintura", "Quantidade": 10},
        {"Produto": "cimento CP32", "Categoria": "obra", "Quantidade": 25}
    ]

    
    if not os.path.exists(ARQUIVO):
        df = pd.DataFrame(dados_iniciais)
        df.to_csv(ARQUIVO, index=False)
        print("Arquivo criado com 2 produtos de exemplo!")
        return

    
    df = pd.read_csv(ARQUIVO)

    if df.empty:
        df = pd.DataFrame(dados_iniciais)
        df.to_csv(ARQUIVO, index=False)
        print("Arquivo estava vazio. Produtos de exemplo foram adicionados!")
    else:
        print("Arquivo carregado com sucesso.")



def consultar_produtos():
    print("\n--- PRODUTOS CADASTRADOS ---")
    df = pd.read_csv(ARQUIVO)

    if df.empty:
        print("Nenhum produto cadastrado.")
    else:
        print(df.to_string(index=False))



def cadastrar_produto():
    print("\n--- CADASTRAR PRODUTO ---")
    produto = input("Produto: ").strip()
    categoria = input("Categoria: ").strip()

    try:
        quantidade = int(input("Quantidade: "))
    except:
        print("Quantidade inválida, usando 0.")
        quantidade = 0

    df = pd.read_csv(ARQUIVO)

    if produto in df["Produto"].values:
        df.loc[df["Produto"] == produto, "Quantidade"] += quantidade
        print("Quantidade atualizada!")
    else:
        novo = {"Produto": produto, "Categoria": categoria, "Quantidade": quantidade}
        df = pd.concat([df, pd.DataFrame([novo])], ignore_index=True)
        print("Produto cadastrado!")

    df.to_csv(ARQUIVO, index=False)



def registrar_saida():
    print("\n--- REGISTRAR SAÍDA ---")
    df = pd.read_csv(ARQUIVO)

    produto = input("Produto: ").strip()

    if produto not in df["Produto"].values:
        print("Produto não encontrado!")
        return

    try:
        quantidade = int(input("Quantidade a retirar: "))
    except:
        print("Quantidade inválida.")
        return

    estoque_atual = df.loc[df["Produto"] == produto, "Quantidade"].values[0]

    if quantidade > estoque_atual:
        print(f"Quantidade insuficiente! Estoque atual: {estoque_atual}")
        return

    df.loc[df["Produto"] == produto, "Quantidade"] -= quantidade
    df.to_csv(ARQUIVO, index=False)
    print("Saída registrada com sucesso!")



def relatorio():
    print("\n--- RELATÓRIO BIG DATA ---")
    df = pd.read_csv(ARQUIVO)

    if df.empty:
        print("Nenhum dado para análise.")
        return

    print("\nQuantidade total de itens:", df["Quantidade"].sum())

    print("\nQuantidade por categoria:")
    print(df.groupby("Categoria")["Quantidade"].sum())

    produto_top = df.loc[df["Quantidade"].idxmax()]
    print(f"\nProduto com maior estoque: {produto_top['Produto']} ({produto_top['Quantidade']} unidades)")



def menu():
    inicializar_arquivo()

    while True:
        print("\nOlá! Escolha uma opção:")
        print("1 - Consultar produtos cadastrados")
        print("2 - Cadastrar produto")
        print("3 - Registrar saída do estoque")
        print("4 - Relatório Big Data")
        print("5 - Sair")

        opc = input("Opção: ")

        if opc == "1":
            consultar_produtos()
        elif opc == "2":
            cadastrar_produto()
        elif opc == "3":
            registrar_saida()
        elif opc == "4":
            relatorio()
        elif opc == "5":
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida, tente novamente!")

import os
print(os.getcwd())


menu()
