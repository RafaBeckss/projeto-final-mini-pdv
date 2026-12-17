import json
import os

# Encontra a pasta do arquivo para não dar erro ao abrir o JSON
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_json = os.path.join(pasta_atual, "produtos.json")

# Abre e lê os produtos do JSON
arquivo = open(caminho_json, encoding="utf-8")
produtos = json.load(arquivo)

# ESTOQUE: carrega as quantidades cadastradas
caminho_estoque = os.path.join(pasta_atual, "estoque.json")
with open(caminho_estoque, encoding="utf-8") as arquivo_estoque:
    estoque = json.load(arquivo_estoque)

# Guarda os produtos vendidos para emitir os alertas ao final
codigos_vendidos = set()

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
    # ESTOQUE: mostra a quantidade disponível no catálogo
    print(f"Estoque disponível: {estoque.get(numero, 0)} unidades")

# Encerra a operação se não houver nenhum produto disponível
if not any(estoque.get(codigo, 0) > 0 for codigo in produtos):
    print("Todos os produtos estão esgotados!")
    raise SystemExit

cliente = input("\nNome do cliente: ")

total = 0.0
continuar = "s"

# Loop para adicionar os produtos no carrinho
while continuar == "s":
    numero = input("\nDigite o número do produto: ")

    # ESTOQUE: verifica o código e a disponibilidade
    if numero not in produtos:
        print("Produto não encontrado!")
        continue

    disponivel = estoque.get(numero, 0)
    if disponivel <= 0:
        print("Produto esgotado!")
        continue

    print(f"Estoque disponível: {disponivel} unidades")
    quantidade = int(input("Digite a quantidade: "))

    # ESTOQUE: impede quantidades inválidas ou acima do saldo
    if quantidade <= 0:
        print("Quantidade inválida!")
        continue

    if quantidade > disponivel:
        print("Estoque insuficiente!")
        print(f"Temos apenas {disponivel} unidades disponíveis.")
        continue

    # Busca o nome e o preço do produto escolhido no JSON
    nome = produtos[numero]["nome"]
    preco = produtos[numero]["preco"]

    subtotal = preco * quantidade
    total = total + subtotal

    # ESTOQUE: reserva as unidades em memória, sem gravar o JSON
    estoque[numero] = disponivel - quantidade
    codigos_vendidos.add(numero)
    print(f"Estoque restante após reserva: {estoque[numero]} unidades")

    print(f"\nProduto: {nome} | Subtotal: R$ {subtotal:.2f}")
    continuar = input("\nDeseja adicionar outro produto? (s/n): ")

    # Evita que o carrinho continue se todo o estoque estiver reservado
    if continuar == "s" and not any(estoque.get(codigo, 0) > 0 for codigo in produtos):
        print("Não há mais produtos disponíveis. Finalizando o carrinho.")
        break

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

# ESTOQUE: confirma a venda antes de gravar as quantidades
confirmacao = input("\nConfirmar venda? (s/n): ").strip().lower()
while confirmacao not in ("s", "n"):
    confirmacao = input("Digite s para confirmar ou n para cancelar: ").strip().lower()

if confirmacao == "n":
    print("Venda cancelada. Estoque não alterado.")
    raise SystemExit

# Grava primeiro em um arquivo temporário para proteger o JSON original
caminho_temporario = caminho_estoque + ".tmp"
try:
    with open(caminho_temporario, "w", encoding="utf-8") as arquivo_estoque:
        json.dump(estoque, arquivo_estoque, indent=4, ensure_ascii=False)
    os.replace(caminho_temporario, caminho_estoque)
except OSError as erro:
    print(f"Não foi possível salvar o estoque: {erro}")
    print("Venda não confirmada.")
    raise SystemExit(1)

print("Venda confirmada. Estoque atualizado!")

# ESTOQUE: informa a situação dos produtos vendidos
for codigo in sorted(codigos_vendidos, key=int):
    if estoque[codigo] == 0:
        print(f"{produtos[codigo]['nome']}: ALERTA: Produto esgotado!")
    elif estoque[codigo] <= 3:
        print(f"{produtos[codigo]['nome']}: ALERTA: Estoque baixo!")
    else:
        print(f"{produtos[codigo]['nome']}: Estoque atualizado com sucesso!")

print(f"Obrigado por comprar na NetByte, {cliente}!")
