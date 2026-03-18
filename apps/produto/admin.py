from django.contrib import admin
from .models import Produto, Movimentacao


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ["id", "nome", "sku", "quantidade_estoque", "estoque_minimo"]
    search_fields = ["nome", "sku"]


@admin.register(Movimentacao)
class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ["id", "produto", "tipo", "quantidade", "criado_em"]
    search_fields = ["produto__nome", "produto__sku"]
    list_filter = ["tipo", "criado_em"]
