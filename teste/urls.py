from django.urls import path
from teste.views import PessoaListView, PessoaCreateView, PessoaUpdateView, PessoaDeleteView, CachorroListView, CachorroCreateView, CachorroUpdateView, CachoroDeleteView

urlpatterns = [path('pessoa/', PessoaListView.as_view(), name = 'pessoa_list'),
               path('pessoa/novo', PessoaCreateView.as_view(), name = 'pessoa_create'),
               path('pessoa/<int:pk>/editar', PessoaUpdateView.as_view(), name = 'pessoa_update'),
               path('pessoa/<int:pk>/deletar', PessoaDeleteView.as_view(), name = 'pessoa_delete'),
               ##
               path('cachorro/', CachorroListView.as_view(), name = 'cachorro_list'),
               path('cachorro/novo', CachorroCreateView.as_view(), name = 'cachorro_create'),
               path('cachorro/<int:pk>/editar', CachorroUpdateView.as_view(), name = 'cachorro_update'),
               path('cachorro/<int:pk>deletar', CachoroDeleteView.as_view(), name = 'cachorro_delete')]