import json
import os

# Encontra a pasta do arquivo para não dar erro ao abrir o JSON
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_json = os.path.join(pasta_atual, "produtos.json")

# Abre e lê os produtos do JSON
arquivo = open(caminho_json, encoding="utf-8")
produtos = json.load(arquivo)

# Mensagem de boas-vindas da loja
print("==========================================")
print("====== Bem-vindo(a) a loja NetByte! ======")
print("==========================================")
print(" Hardware, Periféricos e Eletrônicos ")
print("\nNa NetByte você encontra tudo em eletrônicos e hardware")
print("para montar o seu setup com o melhor custo-benefício!")

# Mostra o catálogo direto na tela (visual original)
print("\n===== CATÁLOGO NETBYTE =====\n")
for numero, item in produtos.items():
    print(f"{numero} - {item['nome']} - R$ {item['preco']:.2f}")

cliente = input("\nNome do cliente: ")

total = 0.0
continuar = "s"

# Loop para adicionar os produtos no carrinho
while continuar == "s":
    numero = input("\nDigite o número do produto: ")
    quantidade = int(input("Digite a quantidade: "))

    # Busca o nome e o preço do produto escolhido no JSON
    nome = produtos[numero]["nome"]
    preco = produtos[numero]["preco"]

    subtotal = preco * quantidade
    total = total + subtotal

    print(f"\nProduto: {nome} | Subtotal: R$ {subtotal:.2f}")
    continuar = input("\nDeseja adicionar outro produto? (s/n): ")

# Regra dos 10% de desconto acima de R$ 100,00
if total > 100.00:
    desconto = total * 0.10
else:
    desconto = 0.0

valor_final = total - desconto

# Mostra a nota fiscal completa na tela (visual original)
print("\n==============================================")
print(" RESUMO DA COMPRA ")
print("==============================================")
print(f"Cliente: {cliente}")
print("----------------------------------------------")
print(f"Total bruto: R$ {total:.2f}")
print(f"Desconto (10%): R$ {desconto:.2f}")
print(f"TOTAL A PAGAR: R$ {valor_final:.2f}")
print("==============================================")
print(f"Obrigado por comprar na NetByte, {cliente}!")
