import requests

BASE_URL = "http://127.0.0.1:8000"


def servidor_ativo():
    resposta = requests.get(f"{BASE_URL}/")
    print("\nResposta do servidor:")
    print(resposta.json())


def listar_clientes():
    resposta = requests.get(f"{BASE_URL}/clientes")
    clientes = resposta.json()

    print("\nLista de clientes:")
    if not clientes:
        print("Nenhum cliente encontrado.")
    else:
        for cliente in clientes:
            print(cliente)


def buscar_cliente_por_id():
    id_cliente = input("Digite o ID do cliente: ")
    resposta = requests.get(f"{BASE_URL}/clientes/{id_cliente}")

    if resposta.status_code == 200:
        print("\nCliente encontrado:")
        print(resposta.json())
    else:
        print("\nCliente não encontrado.")


def cliente_mais_antigo():
    resposta = requests.get(f"{BASE_URL}/clientes/mais-antigo")

    if resposta.status_code == 200:
        print("\nCliente mais antigo:")
        print(resposta.json())
    else:
        print("\nNenhum cliente encontrado.")


def inserir_cliente():
    print("\n--- Inserir novo cliente ---")
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    tempo_cadastro = int(input("Tempo de cadastro (anos): "))
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    dados = {
        "nome": nome,
        "idade": idade,
        "tempo_cadastro": tempo_cadastro,
        "usuario": usuario,
        "senha": senha
    }

    resposta = requests.post(f"{BASE_URL}/clientes", json=dados)

    if resposta.status_code == 200 or resposta.status_code == 201:
        print("\nCliente inserido com sucesso!")
        print(resposta.json())
    else:
        print("\nErro ao inserir cliente.")


def atualizar_cliente():
    print("\n--- Atualizar cliente ---")
    id_cliente = input("ID do cliente: ")
    campo = input("Campo para atualizar (nome, idade, tempo_cadastro, usuario, senha): ")
    valor = input("Novo valor: ")

    dados = {
        "campo": campo,
        "valor": valor
    }

    resposta = requests.patch(f"{BASE_URL}/clientes/{id_cliente}", json=dados)

    if resposta.status_code == 200:
        print("\nCliente atualizado com sucesso!")
        print(resposta.json())
    else:
        print("\nErro ao atualizar cliente.")


def remover_cliente():
    id_cliente = input("Digite o ID do cliente a remover: ")
    resposta = requests.delete(f"{BASE_URL}/clientes/{id_cliente}")

    if resposta.status_code == 200:
        print("\nCliente removido com sucesso!")
    else:
        print("\nErro ao remover cliente.")


def menu():
    while True:
        print("""
========= MENU CLIENTE =========
1 - Verificar servidor ativo
2 - Listar todos os clientes
3 - Buscar cliente por ID
4 - Cliente mais antigo
5 - Inserir novo cliente
6 - Atualizar cliente
7 - Remover cliente
0 - Sair
================================
""")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            servidor_ativo()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            buscar_cliente_por_id()
        elif opcao == "4":
            cliente_mais_antigo()
        elif opcao == "5":
            inserir_cliente()
        elif opcao == "6":
            atualizar_cliente()
        elif opcao == "7":
            remover_cliente()
        elif opcao == "0":
            print("\nEncerrando o cliente...")
            break
        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
