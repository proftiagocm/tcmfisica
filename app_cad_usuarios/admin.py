from django.contrib import admin
from .models import Aluno, RespostaEncontro, ControleModulos

admin.site.register(ControleModulos)

@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'serie', 'turno')

@admin.register(RespostaEncontro)
class RespostaEncontroAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'numero_encontro', 'prob_respondida', 'final_respondida')
    actions = ['limpar_todos_exercicios', 'limpar_resposta_inicial', 'limpar_resposta_final']

    @admin.action(description='Limpar todos os exercícios de fixação')
    def limpar_todos_exercicios(self, request, queryset):
        queryset.update(
            exercicio_1=None,
            exercicio_2=None,
            exercicio_3=None,
            exercicio_4=None,
            exercicio_5=None
        )

    @admin.action(description='Limpar problematização inicial')
    def limpar_resposta_inicial(self, request, queryset):
        queryset.update(resposta_inicial=None, prob_respondida=False)

    @admin.action(description='Limpar questionário final')
    def limpar_resposta_final(self, request, queryset):
        queryset.update(resposta_final=None, final_respondida=False)