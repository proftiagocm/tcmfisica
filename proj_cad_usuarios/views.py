from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from app_cad_usuarios.models import Aluno, RespostaEncontro, ControleModulos
from django.views.decorators.clickjacking import xframe_options_sameorigin

import os
from django.conf import settings
from django.http import HttpResponse


@xframe_options_sameorigin
def geometric_optics_view(request):
    caminho_1 = os.path.join(settings.BASE_DIR, 'app_cad_usuarios', 'templates', 'geometric_optics.html')
    caminho_2 = os.path.join(settings.BASE_DIR, 'app_cad_usuarios', 'templates', 'app', 'geometric_optics.html')
    
    caminho_final = caminho_1 if os.path.exists(caminho_1) else caminho_2
    
    with open(caminho_final, 'r', encoding='utf-8') as f:
        return HttpResponse(f.read())
    

def obter_status_global():
    config = ControleModulos.objects.first()
    if not config:
        return {f"modulo{i}_liberado": False for i in range(1, 9)}
    return {
        "modulo1_liberado": config.modulo1_liberado,
        "modulo2_liberado": config.modulo2_liberado,
        "modulo3_liberado": config.modulo3_liberado,
        "modulo4_liberado": config.modulo4_liberado,
        "modulo5_liberado": config.modulo5_liberado,
        "modulo6_liberado": config.modulo6_liberado,
        "modulo7_liberado": config.modulo7_liberado,
        "modulo8_liberado": config.modulo8_liberado,
    }

def home(request):
    aluno = Aluno.objects.filter(id=request.session.get('aluno_id')).first()
    context = {"aluno": aluno}
    context.update(obter_status_global())
    return render(request, 'usuarios/home.html', context)

def dados_alunos(request):
    aluno = Aluno.objects.filter(id=request.session.get('aluno_id')).first()
    if not aluno:
        return redirect('login_aluno')
    context = {"aluno": aluno}
    context.update(obter_status_global())
    return render(request, 'usuarios/dados_alunos.html', context)

def verificar_acesso(numero):
    config = ControleModulos.objects.first()
    if not config:
        return False
    return getattr(config, f"modulo{numero}_liberado", False)

def encontro1(request):
    if not request.session.get('aluno_id'): return redirect('login_aluno')
    if not verificar_acesso(1): return redirect('home')
    aluno = Aluno.objects.get(id=request.session.get('aluno_id'))
    resposta, _ = RespostaEncontro.objects.get_or_create(aluno=aluno, numero_encontro=1)
    return render(request, 'usuarios/encontro1.html', {'resposta': resposta})

def encontro2(request):
    if not request.session.get('aluno_id'): return redirect('login_aluno')
    if not verificar_acesso(2): return redirect('home')
    aluno = Aluno.objects.get(id=request.session.get('aluno_id'))
    resposta, _ = RespostaEncontro.objects.get_or_create(aluno=aluno, numero_encontro=2)
    return render(request, 'usuarios/encontro2.html', {'resposta': resposta})

def encontro3(request):
    if not request.session.get('aluno_id'): return redirect('login_aluno')
    if not verificar_acesso(3): return redirect('home')
    aluno = Aluno.objects.get(id=request.session.get('aluno_id'))
    resposta, _ = RespostaEncontro.objects.get_or_create(aluno=aluno, numero_encontro=3)
    return render(request, 'usuarios/encontro3.html', {'resposta': resposta})

def encontro4(request):
    if not request.session.get('aluno_id'): return redirect('login_aluno')
    if not verificar_acesso(4): return redirect('home')
    aluno = Aluno.objects.get(id=request.session.get('aluno_id'))
    resposta, _ = RespostaEncontro.objects.get_or_create(aluno=aluno, numero_encontro=4)
    return render(request, 'usuarios/encontro4.html', {'resposta': resposta})

def encontro5(request):
    if not request.session.get('aluno_id'): return redirect('login_aluno')
    if not verificar_acesso(5): return redirect('home')
    aluno = Aluno.objects.get(id=request.session.get('aluno_id'))
    resposta, _ = RespostaEncontro.objects.get_or_create(aluno=aluno, numero_encontro=5)
    return render(request, 'usuarios/encontro5.html', {'resposta': resposta})

def login_aluno(request):
    return render(request, 'usuarios/login_Aluno.html')

def matricula_alunos(request):
    return render(request, 'usuarios/matricula_aluno.html')

@csrf_exempt
def logar_aluno(request):
    if request.method == "POST":
        email = request.POST.get('email_user')
        senha = request.POST.get('senha_user')
        try:
            aluno = Aluno.objects.get(email=email, senha=senha)
            request.session['aluno_id'] = aluno.id
            return redirect('dados_alunos')
        except Aluno.DoesNotExist:
            return render(request, 'usuarios/login_Aluno.html', {'error': 'E-mail ou senha incorretos.'})
    return render(request, 'usuarios/login_Aluno.html')

def logout_aluno(request):
    request.session.flush()
    return redirect('home')

@csrf_exempt
def matricula_aluno(request):
    if request.method == "POST":
        try:
            nome = request.POST.get('nome')
            email = request.POST.get('email')
            senha = request.POST.get('senha')
            serie = request.POST.get('serie')
            turno = request.POST.get('turno')
            if Aluno.objects.filter(email=email).exists():
                return JsonResponse({'status': 'error', 'message': 'E-mail já cadastrado.'}, status=400)
            Aluno.objects.create(nome=nome, email=email, senha=senha, serie=serie, turno=turno)
            return JsonResponse({'status': 'success', 'message': 'Matrícula realizada!'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    return render(request, 'usuarios/matricula_aluno.html')

@csrf_exempt
def gravar_resposta(request):
    if request.method == "POST":
        aluno_id = request.session.get('aluno_id')
        if not aluno_id: return JsonResponse({'status': 'error'}, status=403)
        try:
            aluno = Aluno.objects.get(id=aluno_id)
            numero_encontro = request.POST.get('numero_encontro')
            tipo = request.POST.get('tipo_pergunta')
            texto = request.POST.get('resposta')
            res, _ = RespostaEncontro.objects.get_or_create(aluno=aluno, numero_encontro=numero_encontro)
            if tipo == 'inicial':
                res.resposta_inicial = texto
                res.prob_respondida = True
            elif tipo == 'final':
                res.resposta_final = texto
                res.final_respondida = True
            elif tipo.startswith('exercicio_fixacao_'):
                num = tipo.split('_')[-1]
                setattr(res, f'exercicio_{num}', texto)
            res.save()
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    return JsonResponse({'status': 'error'}, status=405)