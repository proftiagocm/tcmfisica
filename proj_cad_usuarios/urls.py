from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', views.home, name='home'),
    path('dados_alunos/', views.dados_alunos, name='dados_alunos'),
    
    path('matricula/', views.matricula_alunos, name='matricula'),
    path('matricula_aluno/', views.matricula_aluno, name='matricula_aluno'),
    
    path('login_aluno/', views.login_aluno, name='login_aluno'),
    path('logar_aluno/', views.logar_aluno, name='logar_aluno'),
    path('logout/', views.logout_aluno, name='logout'),
    
    path('encontro1/', views.encontro1, name='encontro1'),
    path('encontro2/', views.encontro2, name='encontro2'),
    path('encontro3/', views.encontro3, name='encontro3'),
    path('encontro4/', views.encontro4, name='encontro4'),
    path('encontro5/', views.encontro5, name='encontro5'),
    path('gravar_resposta/', views.gravar_resposta, name='gravar_resposta'),

    path('optica/', views.geometric_optics_view, name='geometric_optics'),
]