# Lista de compras
lista_compras = ["Leite", "Pão", "Ovos", "Queijo", "Arroz"]

# Variáveis strings
nome_supermercado = "Supermercado Central"
cliente = "João Silva"

# Exibir informações
print(f"Cliente: {cliente}")
print(f"Local: {nome_supermercado}")
print(f"\nLista de Compras ({len(lista_compras)} itens):")

# Percorrer a lista
for i, item in enumerate(lista_compras, 1):
    print(f"{i}. {item}")

# Adicionar novo item
novo_item = "Café"
lista_compras.append(novo_item)
print(f"\nItem adicionado: {novo_item}")
print(f"Total de itens agora: {len(lista_compras)}")