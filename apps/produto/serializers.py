from rest_framework import serializers
from .models import Produto, Movimentacao


class ProdutoSerializer(serializers.ModelSerializer):
    estoque_baixo = serializers.ReadOnlyField()

    class Meta:
        model = Produto
        fields = [
            "id",
            "nome",
            "sku",
            "quantidade_estoque",
            "estoque_minimo",
            "estoque_baixo",
            "criado_em",
            "atualizado_em",
        ]


class MovimentacaoSerializer(serializers.ModelSerializer):
    produto_nome = serializers.ReadOnlyField(source="produto.nome")

    class Meta:
        model = Movimentacao
        fields = [
            "id",
            "produto",
            "produto_nome",
            "tipo",
            "quantidade",
            "observacao",
            "criado_em",
        ]
