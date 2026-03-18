from rest_framework.routers import DefaultRouter
from .views import ProdutoViewSet, MovimentacaoViewSet

router = DefaultRouter()
router.register(r"produtos", ProdutoViewSet, basename="produtos")
router.register(r"movimentacoes", MovimentacaoViewSet, basename="movimentacoes")

urlpatterns = router.urls