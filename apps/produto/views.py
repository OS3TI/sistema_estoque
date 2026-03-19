from django.db.models import Q
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Produto, Movimentacao
from .serializers import ProdutoSerializer, MovimentacaoSerializer


class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        busca = self.request.query_params.get("busca")
        estoque_baixo = self.request.query_params.get("estoque_baixo")

        if busca:
            queryset = queryset.filter(
                Q(nome__icontains=busca) | Q(sku__icontains=busca)
            )

        if estoque_baixo == "true":
            ids = [
                produto.id
                for produto in queryset
                if produto.quantidade_estoque <= produto.estoque_minimo
            ]
            queryset = queryset.filter(id__in=ids)

        return queryset

    @action(detail=False, methods=["get"], url_path="dashboard")
    def dashboard(self, request):
        produtos = Produto.objects.all()
        total_produtos = produtos.count()
        total_itens = sum(produto.quantidade_estoque for produto in produtos)
        total_alertas = sum(
            1 for produto in produtos
            if produto.quantidade_estoque <= produto.estoque_minimo
        )

        return Response({
            "total_produtos": total_produtos,
            "total_itens": total_itens,
            "total_alertas": total_alertas,
        })


class MovimentacaoViewSet(viewsets.ModelViewSet):
    queryset = Movimentacao.objects.select_related("produto").all()
    serializer_class = MovimentacaoSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        movimentacao = serializer.save()
        return Response(
            self.get_serializer(movimentacao).data,
            status=status.HTTP_201_CREATED
        )
