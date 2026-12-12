"""Textos inocentes que a correcao NAO pode barrar, e textos que tem que continuar barrando. uso: python3 -I guarda.py (roda contra o lote.py desta pasta)"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lote as L

BASE = {k: 'ok' for k in L.OBRIGATORIOS}
BASE.update({'id': '01', 'origem': '🟢', 'nivel': 'Consciente do produto', 'titulo_meta': 'Dono de academia: avaliacao fisica no plano',
             'cta': 'Toca no botao e chama a gente no WhatsApp pra marcar sua avaliacao fisica', 'gancho': 'Dono de academia, olha essa avaliacao fisica', 'corpo': 'texto neutro'})
LOTE = {'destino': 'whatsapp', 'publico': ['dono de academia', 'academia'], 'servico': [], 'produto': ['Metodo Exemplo']}  # servico vazio: estes casos testam outras regras
SA = {'nicho': 'saude'}

def b(campos, lote=None):
    c = dict(BASE); c.update(campos); lt = dict(LOTE); lt.update(lote or {})
    return L.checar_criativo(c, lt)[0]

PASSA = [
    ({'titulo_meta': 'Dono de academia: tem certeza que a recepcao responde?'}, None),
    ({'titulo_meta': 'Dono de academia: voce vai ter que responder rapido'}, None),
    ({'titulo_meta': 'Dono de academia: a sala nao vai lotar sozinha'}, None),
    ({'titulo_meta': 'Dono de academia: aluno novo custa 5 vezes mais que manter'}, None),
    ({'titulo_meta': 'Dono de academia: o aluno some na terceira semana?'}, None),
    ({'titulo_meta': 'Dono de academia: o aluno some depois de 3 semanas?'}, None),
    ({'titulo_meta': 'Dono de academia: atendo academias ha mais de 10 anos'}, None),
    ({'corpo': 'Os 3 primeiros meses do aluno decidem tudo'}, None),
    ({'corpo': 'Na ultima turma, 8 alunos voltaram a treinar'}, None),
    ({'corpo': 'O aluno que fica 3 meses sem pagar some'}, None),
    ({'corpo': 'O aluno desiste pela metade do plano'}, None),
    ({'corpo': 'Economize 2 horas por dia na recepcao'}, None),
    ({'corpo': 'A partir de 3 treinos por semana o aluno fica'}, None),
    ({'corpo': 'Aberta a partir das 6h'}, None),
    ({'corpo': 'Treine 3x de 30 minutos por semana'}, None),
    ({'corpo': 'Academias com resposta rapida tem 30% a menos de cancelamento'}, None),
    ({'corpo': 'A gestao do anuncio fica por nossa conta'}, None),
    ({'corpo': 'Cardapio isento de lactose'}, None),
    ({'corpo': 'A aula termina as 20h'}, None),
    ({'corpo': 'Uma academia com mais de 20 anos'}, None),
    ({'corpo': 'Profissional com mais de 10 anos no mercado'}, None),
    ({'corpo': 'A academia chegou aos 50 alunos em marco'}, None),
    ({'corpo': 'A mae do aluno ligou reclamando da recepcao'}, None),
    ({'corpo': 'A moca da recepcao demorou 2 horas pra responder'}, None),
    ({'corpo': "What's up, dono de academia"}, None),
    ({'corpo': 'Facebook e Instagram no mesmo anuncio'}, None),
    ({'corpo': 'A dor nas costas acaba com o seu dia'}, SA),
    ({'corpo': 'Agende uma sessao de avaliacao'}, SA),
    ({'corpo': 'Atendemos de segunda ate sexta'}, SA),
    ({'corpo': 'A avaliacao fisica ajuda a acompanhar sua evolucao'}, SA),
    ({'corpo': 'Treino de 45 minutos com acompanhamento'}, SA),
    ({'corpo': 'O pneu furou numa sexta. Coberturas, carencias, limites e condicoes conforme o regulamento da associacao. Consulte antes de contratar.'}, {'nicho': 'veicular'}),
    ({'headline_tela': 'Leak de memoria no app'}, {'nicho_restrito': ['poker']}),
]
BARRA = [
    ({'corpo': 'Depois dos 40 seus hormonios mudam'}, None),
    ({'corpo': 'Depois dos 40 anos, treinando forte, o joelho reclama'}, None),
    ({'corpo': 'Mulher acima de 40'}, None),
    ({'corpo': 'Treino para idosos'}, None),
    ({'corpo': 'Maes que nao tem tempo pra treinar'}, None),
    ({'titulo_meta': 'Dono de academia: ganhe 2 mil por mes'}, None),
    ({'titulo_meta': 'Dono de academia: ganhe 5000 por mes'}, None),
    ({'titulo_meta': 'Dono de academia: 50 mil com poucos alunos'}, None),
    ({'titulo_meta': 'Dono de academia: dobre seus alunos'}, None),
    ({'titulo_meta': 'Dono de academia: 100% garantido'}, None),
    ({'titulo_meta': 'Dono de academia: resultado 100% em 30 dias'}, None),
    ({'corpo': 'Restam 5 vagas', 'oferta_liberada': 'false'}, None),
    ({'corpo': 'O bioestimulador acaba com a flacidez'}, SA),
    ({'gancho': 'Voce, cliente acima do peso?'}, None),
    ({'corpo': 'Cobertura total conforme o regulamento da associacao.'}, {'nicho': 'veicular'}),
    ({'headline_tela': 'Os pokers da semana'}, {'nicho_restrito': ['poker']}),
    ({'headline_tela': 'Joguei a mesa inteira'}, {'nicho_restrito': ['mesa']}),
]
f = 0
for campos, lt in PASSA:
    r = b(campos, lt)
    if r: f += 1; print('BARROU A TOA', campos, '|', r)
for campos, lt in BARRA:
    r = b(campos, lt)
    if not r: f += 1; print('DEIXOU PASSAR', campos)
print(f'{len(PASSA) + len(BARRA) - f} de {len(PASSA) + len(BARRA)} certos')
sys.exit(1 if f else 0)
