from django.db import models
from django.core.exceptions import ValidationError


class Produto(models.Model):
    nome = models.CharField(max_length=120)
    sku = models.CharField(max_length=50, unique=True)
    quantidade_estoque = models.PositiveIntegerField(default=0)
    estoque_minimo = models.PositiveIntegerField(default=5)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome

    @property
    def estoque_baixo(self):
        return self.quantidade_estoque <= self.estoque_minimo


class Movimentacao(models.Model):
    TIPO_ENTRADA = "entrada"
    TIPO_SAIDA = "saida"

    TIPOS = [
        (TIPO_ENTRADA, "Entrada"),
        (TIPO_SAIDA, "Saída"),
    ]

    produto = models.ForeignKey(
        Produto,
        on_delete=models.CASCADE,
        related_name="movimentacoes"
    )
    tipo = models.CharField(max_length=10, choices=TIPOS)
    quantidade = models.PositiveIntegerField()
    observacao = models.CharField(max_length=255, blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def clean(self):
        if self.quantidade <= 0:
            raise ValidationError("A quantidade deve ser maior que zero.")

        if self.tipo == self.TIPO_SAIDA and self.produto_id:
            if self.produto.quantidade_estoque < self.quantidade:
                raise ValidationError("Estoque insuficiente para realizar a saída.")

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        self.full_clean()

        if is_new:
            if self.tipo == self.TIPO_ENTRADA:
                self.produto.quantidade_estoque += self.quantidade
            elif self.tipo == self.TIPO_SAIDA:
                self.produto.quantidade_estoque -= self.quantidade

            self.produto.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.produto.nome} ({self.quantidade})"
