#!/usr/bin/env python3
"""Testes do conferente lote.py. Rodar depois de qualquer mudanca nas regras:
  python3 -I ~/.claude/skills/copy-anuncio/scripts/testes_lote.py
Cada caso diz se o texto tem que ser BARRADO ou PASSAR. Os casos vieram das 2 rodadas de revisao de 17/10/2026.
Roda junto testes_casos.py (125 casos de redator) e testes_guarda.py (50 textos inocentes)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lote as L

BASE = {k: 'ok' for k in L.OBRIGATORIOS}
BASE.update({'id': '01', 'origem': '🟢', 'nivel': 'Consciente do produto', 'titulo_meta': 'Dono de academia: avaliacao fisica no plano',
             'cta': 'Toca no botao e chama a gente no WhatsApp pra marcar sua avaliacao fisica', 'gancho': 'Dono de academia, olha essa avaliacao fisica', 'corpo': 'texto neutro'})
LOTE = {'destino': 'whatsapp', 'publico': ['dono de academia', 'academia'], 'servico': ['avaliacao fisica', 'plano'], 'produto': ['Metodo Exemplo']}

def barrou(campos=None, lote=None):
    c = dict(BASE); c.update(campos or {})
    lt = dict(LOTE); lt.update(lote or {})
    b, _ = L.checar_criativo(c, lt)
    return b

TITULO_BARRA = [
    'Dono de academia: fature R$50 mil', 'Dono de academia: ganhe 10k por mes', 'Dono de academia: faturei 80k no mes', 'Dono de academia: faturamos alto',
    'Dono de academia: rumo ao primeiro milhao', 'Dono de academia: 7 digitos com a sala', 'Dono de academia: fique milionario', 'Dono de academia lucrando todo mes',
    'Dono de academia: mais grana no caixa', 'Dono de academia: ganhe dinheiro com a sala', 'Dono de academia: renda extra com a sala',
    'Dono de academia: sala cheia em 30 dias', 'Dono de academia: sala cheia em apenas 7 dias', 'Dono de academia: em ate 30 dias', 'Dono de academia: em sete dias',
    'Dono de academia: em 1 ano', 'Dono de academia: nos proximos 30 dias', 'Dono de academia: ate o final do mes', 'Dono de academia: 30 dias pra lotar a sala',
    'Dono de academia: no primeiro mes', 'Dono de academia: dentro de 3 meses',
    'Dono de academia: resultado garantido', 'Dono de academia: 100% garantido', 'Dono de academia: sem riscos', 'Dono de academia: risco zero',
    'Dono de academia: voce vai lotar a sala', 'Dono de academia: sucesso certo', 'Dono de academia: dobre seus alunos',
    'Dono de academia: nossa mentoria', 'Dono de academia: Mentorias abertas', 'Dono de academia: conheca o Metodo Exemplo',
    'Sala cheia sem esforco', 'Mulher acima de 40: academia certa',
]
TITULO_PASSA = [
    'Dono de academia: se voce parar de trabalhar, a renda para.', 'Dono de academia: 3 mil alunos ja passaram pela avaliacao fisica',
    'Academia: a dobra do joelho no agachamento e a avaliacao fisica', 'Dono de academia: entenda em 2 minutos a avaliacao fisica',
    'Dono de academia: o lucro some no fim do mes?', 'Academia em Curitiba com avaliacao fisica', 'Academias com plano e avaliacao fisica',
    'Dono de academia: avaliacao fisica em dia', 'Dono de academia: plano da semana',
]
CORPO_BARRA = [
    'Avaliacao gratuita essa semana', 'Primeira aula de graca', 'Plano por 99 reais', 'Sem taxa de matricula', '50% off no anual', 'So esta semana, acaba sexta',
    'Restam 5 vagas', 'Ultimas vagas da turma', 'Garantia de 7 dias', 'Resultado garantido ou seu dinheiro de volta', 'Eu garanto a sala cheia',
    'Chama no zap', 'chama no zapzinho', 'Zap!', 'E tu, ja tentou?', 'Sua academia \u2014 cheia', '– Voce ja tentou?\n– Ja.', 'Sua academia – cheia',
    'Sua academia \u2015 cheia', 'Anuncio no FB', 'Se voce tem 40 anos e quer treinar', 'Pra quem passou dos 50',
]
CORPO_PASSA = [
    'Nos ultimos 12 anos atendi 300 academias', 'O ultimo passo e a recepcao responder rapido', 'Meu instrutor ganhou promocao quando a sala lotou',
    'Academia sem vaga de estacionamento perde aluno', 'O preco de deixar a recepcao sem resposta e o aluno ir embora', 'Tutorial do tutor da Zapata na garagem',
    'Atualiza o cadastro', 'Ha mais de 15 anos de mercado', 'Desde 2010, 14 anos atendendo academias', 'Academia com mais de 20 anos de historia', 'O mentor dele treina aqui', 'Rendimento fisico melhora', 'De 10-20 repeticoes, a - b', '92% dos donos de academia leem avaliacoes',
]

def main():
    falhas = 0
    for t in TITULO_BARRA:
        if not barrou({'titulo_meta': t}, {'servico': []}):
            print('DEVIA BARRAR titulo:', t); falhas += 1
    for t in TITULO_PASSA:
        b = barrou({'titulo_meta': t}, {'servico': []})
        if b:
            print('BARROU A TOA titulo:', t, '|', b); falhas += 1
    for t in CORPO_BARRA:
        if not barrou({'corpo': t}):
            print('DEVIA BARRAR corpo:', repr(t)); falhas += 1
    for t in CORPO_PASSA:
        b = barrou({'corpo': t})
        if b:
            print('BARROU A TOA corpo:', t, '|', b); falhas += 1
    extras = [
        ('destino WhatsApp maiusculo sem CTA de WhatsApp', barrou({'cta': 'Fala com a gente'}, {'destino': 'WhatsApp '}), True),
        ('destino site com preco', barrou({'corpo': 'Consultoria por R$ 997'}, {'destino': 'site'}), True),
        ('venda direta com preco', barrou({'corpo': 'Por R$ 47 hoje', 'cta': 'Garanta o seu'}, {'destino': 'venda_direta', 'servico': []}), False),
        ('oferta liberada', barrou({'corpo': 'Restam 5 vagas', 'oferta_liberada': True}), False),
        ('sem semaforo', barrou({'origem': ''}), True),
        ('vermelho sem motivo', barrou({'origem': '🔴'}), True),
        ('vermelho com motivo', barrou({'origem': '🔴', 'origem_motivo': 'ideia minha do angulo 44'}), False),
        ('placeholder do modelo', barrou({'gancho': L.PH}), True),
        ('saude com cura', barrou({'corpo': 'Isso cura a dor nas costas'}, {'nicho': 'saude'}), True),
        ('saude tratar na raiz', barrou({'corpo': 'A gente vai tratar na raiz'}, {'nicho': 'saude'}), True),
        ('atributo no gancho', barrou({'gancho': 'Voce esta acima do peso?'}), True),
        ('veicular cobertura', barrou({'corpo': 'Roubo e furto estao cobertos. conforme o regulamento'}, {'nicho': 'veicular'}), True),
        ('veicular sem disclaimer', barrou({'corpo': 'O pneu furou numa sexta'}, {'nicho': 'veicular'}), True),
        ('veicular ok', barrou({'corpo': 'O pneu furou numa sexta. Coberturas conforme o regulamento da associacao.'}, {'nicho': 'veicular'}), False),
        ('nicho restrito na tela', barrou({'headline_tela': 'O erro de poker'}, {'nicho_restrito': ['poker']}), True),
        ('nicho restrito so no corpo', barrou({'corpo': 'quem joga poker sabe'}, {'nicho_restrito': ['poker']}), False),
        ('bet nao barra alfabeto', barrou({'titulo_meta': 'Dono de academia: alfabeto da avaliacao fisica'}, {'nicho_restrito': ['bet']}), False),
        ('servico fora do titulo e gancho', barrou({'titulo_meta': 'Dono de academia: parou na terceira semana?', 'gancho': 'Olha isso'}), True),
        ('condicao segmenta', barrou({'titulo_meta': 'Parou de treinar na terceira semana? Avaliacao fisica'}, {'condicao': ['parou de treinar']}), False),
        ('peca inexistente', barrou({'pecas': 'A1-H9-B1-C1'}, {'pecas': {'A1': {'H1': 'a', 'B1': 'b', 'C1': 'c'}}}), True),
        ('travessao na estrutura', barrou({'estrutura': 'gancho \u2014 prova'}), True),
        ('servico fora do titulo', barrou({'titulo_meta': 'Dono de academia: parou na terceira semana?'}), True),
        ('servico fora do CTA', barrou({'cta': 'Toca no botao e chama a gente no WhatsApp'}), True),
        ('servico so na headline de tela', barrou({'gancho': 'Olha isso', 'headline_tela': 'Avaliacao fisica completa'}), False),
        ('nicho estetica vira saude', barrou({'corpo': 'Isso cura o rosto cansado'}, {'nicho': 'estetica', 'profissional': 'Dra. Ana Exemplo, CRO 00000'}), True),
        ('nicho invalido nao passa calado', bool(L.checar_lote({'destino': 'whatsapp', 'publico': ['a'], 'nicho': 'beleza', 'criativos': [{'id': '1'}]})[0]), True),
        ('aparencia no titulo em saude', barrou({'titulo_meta': 'Rugas na testa? Avaliacao fisica'}, {'nicho': 'saude'}), True),
        ('tratamento de manchas no titulo', barrou({'titulo_meta': 'Academia: tratamento de manchas e avaliacao fisica'}, {'nicho': 'academia'}), False),
        ('antes e depois em saude', barrou({'prova': '12 - Antes e depois do metodo'}, {'nicho': 'academia'}), True),
        ('depoimento sem resultados podem variar', barrou({'prova': '16 - Depoimento em video'}, {'nicho': 'academia'}), True),
        ('depoimento com aviso', barrou({'prova': '16 - Depoimento em video', 'corpo': 'Depoimento real. Os resultados podem variar.'}, {'nicho': 'academia'}), False),
        ('estetica sem profissional', barrou({}, {'nicho': 'estetica'}), True),
        ('estetica sem registro na peca', barrou({}, {'nicho': 'estetica', 'profissional': 'Dra. Ana Exemplo, CRO 00000'}), True),
        ('estetica com registro na peca', barrou({'headline_tela': 'Dra. Ana Exemplo, CRO 00000'}, {'nicho': 'estetica', 'profissional': 'Dra. Ana Exemplo, CRO 00000'}), False),
        ('saude: duas sessoes', barrou({'corpo': 'Tudo em duas sessoes'}, {'nicho': 'academia'}), True),
        ('saude: prazo no corpo', barrou({'corpo': 'O resultado aparece em 15 dias'}, {'nicho': 'academia'}), True),
        ('saude: CTA de atendimento', barrou({'cta': 'Chama no WhatsApp, voce vai falar direto com a gente sobre a avaliacao fisica'}, {'nicho': 'academia'}), False),
        ('saude: dizer o que nao resolve', barrou({'corpo': 'Eu mostro o que a avaliacao fisica nao resolve'}, {'nicho': 'academia'}), False),
        ('angulo 67 sem oferta nao avisa', bool(L.checar_criativo({**BASE, 'angulo': '67 - Condicao'}, LOTE)[1]), False),
        ('angulo 60 sem oferta avisa', bool(L.checar_criativo({**BASE, 'angulo': '60 - Garantia'}, LOTE)[1]), True),
        ('remedio com receita', barrou({'corpo': 'Uso toxina botulinica na dose certa'}), True),
        ('google caixa alta', barrou({'corpo': 'AVALIACAO completa'}, {'plataforma': 'google'}), True),
        ('google emoji', barrou({'corpo': 'Avaliacao completa \U0001F4AA'}, {'plataforma': 'google'}), True),
        ('google telefone', barrou({'corpo': 'Liga (47) 99999-0000'}, {'plataforma': 'google'}), True),
        ('sexo masculina', barrou({'titulo_meta': 'Avaliacao fisica masculina pra dono de academia'}), True),
        ('idade a partir dos', barrou({'gancho': 'Avaliacao fisica a partir dos 35'}), True),
        ('travessao com hifen duplo', barrou({'corpo': 'Sua academia -- cheia'}), True),
        ('muleta nao e X, e Y', bool(L.checar_criativo({**BASE, 'corpo': 'Nao e encher, e ajustar'}, LOTE)[1]), True),
    ]
    for nome, b, esperado in extras:
        if bool(b) != esperado:
            print(('DEVIA BARRAR' if esperado else 'BARROU A TOA') + ':', nome, '|', b); falhas += 1
    lb, _ = L.checar_lote({'destino': 'whatsapp', 'publico': ['academia'], 'criativos': []})
    if not lb: print('DEVIA BARRAR: lote vazio'); falhas += 1
    lb, _ = L.checar_lote({'destino': 'whatsapp', 'publico': ['academia'], 'criativos': [
        {'id': '1', 'titulo_meta': 'Academia: sala cheia', 'angulo': 'a', 'dor': 'x'}, {'id': '1', 'titulo_meta': 'Academia, sala cheia!', 'angulo': 'a', 'dor': 'y'}]})
    for esperado in ('id repetido', 'titulos repetidos', 'angulo'):
        if not any(esperado in x for x in lb): print('DEVIA BARRAR no lote:', esperado, lb); falhas += 1
    lb, _ = L.checar_lote({'destino': 'whatsapp', 'publico': ['academia'], 'pecas': {'A1': {'C1': 'Chama no zap'}}, 'criativos': [{'id': '1'}]})
    if not any('peca' in x for x in lb): print('DEVIA BARRAR: peca com zap'); falhas += 1
    total = len(TITULO_BARRA) + len(TITULO_PASSA) + len(CORPO_BARRA) + len(CORPO_PASSA) + len(extras) + 3
    print(f'{total - falhas} de {total} casos certos' + ('' if falhas else '. Tudo certo.'))
    return 1 if falhas else 0

if __name__ == '__main__':
    import subprocess
    r = main()
    for extra in ('testes_casos.py', 'testes_guarda.py'):
        print('\n' + extra + ':')
        out = subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), extra), 'x', 'so_falhas'], capture_output=True, text=True)
        print(out.stdout.strip().splitlines()[-1] if out.stdout.strip() else out.stderr[-400:])
        r = r or out.returncode
    sys.exit(r)
