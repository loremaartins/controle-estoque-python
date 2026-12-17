import json
import os

ARQUIVO = "produtos.json"

def carregar_produtos():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_produtos(produtos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(produtos, f, indent=2, ensure_ascii=False)

def adicionar_produto(nome, quantidade, preco):
    produtos = carregar_produtos()
    produtos.append({
        "id": len(produtos) + 1,
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco
    })
    salvar_produtos(produtos)
    print(f"Produto '{nome}' cadastrado com sucesso!")

def exibir_relatorio():
    produtos = carregar_produtos()
    total_itens = sum(p["quantidade"] for p in produtos)
    valor_total = sum(p["quantidade"] * p["preco"] for p in produtos)
    print("\n--- RELATORIO DE ESTOQUE ---")
    for p in produtos:
        print(f"[{p['id']}] {p['nome']} | Qtd: {p['quantidade']} | Unit: R$ {p['preco']:.2f}")
    print(f"Total de itens: {total_itens} | Valor em estoque: R$ {valor_total:.2f}\n")

if __name__ == "__main__":
    adicionar_produto("Teclado Mecanico", 5, 250.00)
    adicionar_produto("Mouse Gamer", 10, 120.50)
    exibir_relatorio()
