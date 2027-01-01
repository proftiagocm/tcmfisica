from django.db import models

class ControleModulos(models.Model):
    modulo1_liberado = models.BooleanField(default=True, verbose_name="Encontro 1 Libertado")
    modulo2_liberado = models.BooleanField(default=False, verbose_name="Encontro 2 Libertado")
    modulo3_liberado = models.BooleanField(default=False, verbose_name="Encontro 3 Libertado")
    modulo4_liberado = models.BooleanField(default=False, verbose_name="Encontro 4 Libertado")
    modulo5_liberado = models.BooleanField(default=False, verbose_name="Encontro 5 Libertado")
    modulo6_liberado = models.BooleanField(default=False, verbose_name="Encontro 6 Libertado")
    modulo7_liberado = models.BooleanField(default=False, verbose_name="Encontro 7 Libertado")
    modulo8_liberado = models.BooleanField(default=False, verbose_name="Encontro 8 Libertado")

    class Meta:
        verbose_name = "Controlo de Módulos"
        verbose_name_plural = "Controlos de Módulos"

    def __str__(self):
        return "Configuração Global de Acesso"

class Aluno(models.Model):
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=128)
    serie = models.CharField(max_length=20, blank=True, null=True)
    turno = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.nome

class RespostaEncontro(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    numero_encontro = models.IntegerField()
    resposta_inicial = models.TextField(blank=True, null=True)
    prob_respondida = models.BooleanField(default=False)
    resposta_final = models.TextField(blank=True, null=True)
    final_respondida = models.BooleanField(default=False)
    exercicio_1 = models.CharField(max_length=255, blank=True, null=True)
    exercicio_2 = models.CharField(max_length=255, blank=True, null=True)
    exercicio_3 = models.CharField(max_length=255, blank=True, null=True)
    exercicio_4 = models.CharField(max_length=255, blank=True, null=True)
    exercicio_5 = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Encontro {self.numero_encontro} - {self.aluno.nome}"