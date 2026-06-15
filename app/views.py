from django.shortcuts import render
from django.http import HttpResponse

def minha_view(request):
    return HttpResponse("Esta é a minha view!")

def produtos_view(request):
    title = "Lista de Produtos"
    return render(request, 'produtos_dados.html', {'title': title})

def produtos2_view(request):
    itens = {"Notebook", "Mouse", "Teclado", "Monitor"}
    contexto = {
        "title": "Loja Tech",
        "itens_list": itens,
        "total": len(itens)
    }
    return render(request, 'produtos_list.html', contexto)

def vitrine(request):
   contexto = {
       'titulo': 'Vitrine', # string
       'total': 3, # número
       'produtos': [
           'Camiseta',
           'Calça',
           'Boné',
       ], # lista
       'promocao': False, # booleano
   }
   return render(request, 'vitrine.html', contexto)

def produto_detalhe_view(request, produto_id):
    contexto = {
    "title": "Loja Tech",
    "produto_id": produto_id,
    "nome": f"Produto {produto_id}",
    "descricao": f"Descrição do produto {produto_id}",
    "preco": f"R$ {produto_id * 10:.2f}"
    }
    return render(request, 'produto_detalhe.html', contexto)

#QUESTÕES FINAIS 

def sobre_nos(request):
    contexto = {
        'loja': 'Fashion Store',
        'fundacao': 2020,
        'servicos': [
            'Entrega rápida',
            'Troca grátis',
            'Suporte 24h',
        ],
    }
    return render(request, 'sobre.html', contexto)

from django.shortcuts import render

def vitrines(request):
    produtos = [
        {'nome': 'Camiseta', 'preco': 39.90},
        {'nome': 'Calça Jeans', 'preco': 129.90},
        {'nome': 'Boné', 'preco': 45.00},
        {'nome': 'Tênis', 'preco': 219.90},
        {'nome': 'Meia', 'preco': 19.90},
    ]
    contexto = {
        'titulo': 'Nossa Vitrine',
        'produtos': produtos,
        'loja': 'Loja Tech'
    }
    return render(request, 'vitrines.html', contexto)