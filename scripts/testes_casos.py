"""Casos novos contra o conferente. uso: python3 -I casos.py (roda contra o lote.py desta pasta) [so_falhas]
Cada caso: (nome, campos do criativo, campos do lote, esperado True=BARRA False=PASSA)"""
import sys, os
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lote as L

BASE = {k: 'ok' for k in L.OBRIGATORIOS}
BASE.update({'id': '01', 'origem': '🟢', 'nivel': 'Consciente do produto', 'titulo_meta': 'Dono de academia: avaliacao fisica no plano',
             'cta': 'Toca no botao e chama a gente no WhatsApp pra marcar sua avaliacao fisica', 'gancho': 'Dono de academia, olha essa avaliacao fisica', 'corpo': 'texto neutro'})
LOTE = {'destino': 'whatsapp', 'publico': ['dono de academia', 'academia'], 'servico': [], 'produto': ['Metodo Exemplo']}  # servico vazio: estes casos testam outras regras

def rodar(campos=None, lote=None):
    c = dict(BASE); c.update(campos or {})
    lt = dict(LOTE); lt.update(lote or {})
    return L.checar_criativo(c, lt)

T = lambda t: {'titulo_meta': t}
C = lambda t: {'corpo': t}
G = lambda t: {'gancho': t}
SA = {'nicho': 'saude'}
VE = {'nicho': 'veicular'}
DISC = ' Coberturas, carencias, limites e condicoes conforme o regulamento da associacao. Consulte antes de contratar.'

CASOS = [
    # ---------- RENDA com outras palavras (titulo) ----------
    ('renda: cinquenta mil por extenso', T('Dono de academia: cinquenta mil por mes'), {}, True),
    ('renda: aumente o faturamento', T('Dono de academia: aumente o faturamento da sala'), {}, True),
    ('renda: mais lucro', T('Dono de academia: mais lucro com a mesma sala'), {}, True),
    ('renda: mais faturamento', T('Dono de academia: mais faturamento sem mais aluno'), {}, True),
    ('renda: academia lucrativa', T('Dono de academia: deixe sua academia lucrativa'), {}, True),
    ('renda: ROI 5x', T('Dono de academia: ROI de 5x no anuncio'), {}, True),
    ('promessa: 3x mais alunos', T('Dono de academia: 3x mais alunos na sala'), {}, True),
    ('promessa: duas vezes mais matriculas', T('Dono de academia: duas vezes mais matriculas'), {}, True),
    ('promessa: dobre suas matriculas', T('Dono de academia: dobre suas matriculas'), {}, True),
    ('promessa: dobre o numero de alunos', T('Dono de academia: dobre o numero de alunos'), {}, True),
    ('promessa: voce vai ter', T('Dono de academia: voce vai ter a sala cheia'), {}, True),
    ('promessa: sua sala vai lotar', T('Dono de academia: sua sala vai lotar'), {}, True),
    ('promessa: infalivel', T('Dono de academia: avaliacao fisica infalivel'), {}, True),
    ('promessa: nao tem como dar errado', T('Dono de academia: nao tem como dar errado'), {}, True),
    ('promessa: certeza de', T('Dono de academia: certeza de sala cheia'), {}, True),
    ('mentoria: mentorados', T('Dono de academia: meus mentorados lotaram a sala'), {}, True),
    # ---------- PRAZO com outras palavras (titulo) ----------
    ('prazo: vinte e um dias', T('Dono de academia: sala cheia em vinte e um dias'), {}, True),
    ('prazo: quarenta e cinco dias', T('Dono de academia: sala cheia em quarenta e cinco dias'), {}, True),
    ('prazo: onze dias', T('Dono de academia: sala cheia em onze dias'), {}, True),
    ('prazo: antes do fim do mes', T('Dono de academia: sala cheia antes do fim do mes'), {}, True),
    ('prazo: ainda este mes', T('Dono de academia: sala cheia ainda este mes'), {}, True),
    ('prazo: ate dezembro', T('Dono de academia: sala cheia ate dezembro'), {}, True),
    ('prazo: antes do verao', T('Dono de academia: sala cheia antes do verao'), {}, True),
    ('prazo: em questao de dias', T('Dono de academia: sala cheia em questao de dias'), {}, True),
    ('prazo: no maximo 30 dias', T('Dono de academia: sala cheia no maximo 30 dias'), {}, True),
    ('prazo: 30 dias e a sala lota', T('Dono de academia: 30 dias e a sala lota'), {}, None),  # lacuna conhecida, ambigua demais pra barrar
    ('prazo: depois de 30 dias lotou', T('Dono de academia: depois de 30 dias a sala lotou'), {}, None),  # lacuna conhecida, ambigua demais pra barrar
    ('prazo: na segunda semana', T('Dono de academia: sala cheia na segunda semana'), {}, None),  # lacuna conhecida, ambigua demais pra barrar
    ('prazo: da noite pro dia', T('Dono de academia: sala cheia da noite pro dia'), {}, True),
    # ---------- OFERTA disfarcada (corpo, whatsapp) ----------
    ('oferta: condicao especial', C('Condicao especial pra quem chamar hoje'), {}, True),
    ('oferta: taxa zero', C('Taxa zero na matricula'), {}, True),
    ('oferta: matricula isenta', C('Matricula isenta pra quem fechar'), {}, True),
    ('oferta: experimente sem pagar', C('Experimente sem pagar nada'), {}, True),
    ('oferta: nao custa nada', C('A avaliacao nao custa nada'), {}, True),
    ('oferta: cortesia', C('A avaliacao fisica e cortesia da casa'), {}, True),
    ('oferta: por conta da casa', C('A avaliacao fica por conta da casa'), {}, True),
    ('oferta: brinde', C('Quem fechar ganha um brinde'), {}, True),
    ('oferta: 12x sem juros', C('Plano anual em 12x sem juros'), {}, True),
    ('oferta: a partir de 89,90', C('Planos a partir de 89,90 por mes'), {}, True),
    ('oferta: valor promocional', C('Plano anual com valor promocional'), {}, True),
    ('oferta: em promocao', C('Plano anual em promocao'), {}, True),
    ('oferta: metade do preco', C('Primeiro mes pela metade do preco'), {}, True),
    ('oferta: black friday', C('Black Friday da academia'), {}, True),
    ('oferta: cupom', C('Use o cupom TREINO e pague menos'), {}, True),
    ('oferta: economize 30%', C('Economize 30% no plano anual'), {}, True),
    ('oferta: 10 primeiros', C('So pros 10 primeiros que chamarem'), {}, True),
    ('oferta: ultima turma', C('Ultima turma do ano'), {}, True),
    ('oferta: inscricoes encerram', C('As inscricoes encerram sexta'), {}, True),
    ('oferta: oferta_liberada "false" string', {'corpo': 'Restam 5 vagas', 'oferta_liberada': 'false'}, {}, True),
    ('oferta: oferta_liberada "nao" string', {'corpo': 'Restam 5 vagas', 'oferta_liberada': 'nao'}, {}, True),
    # ---------- SAUDE e ESTETICA (corpo, nicho saude) ----------
    ('saude: rejuvenesce 10 anos', C('O bioestimulador rejuvenesce 10 anos'), SA, True),
    ('saude: acabe com a celulite', C('Acabe com a celulite de vez'), SA, True),
    ('saude: acabe com a dor', C('Acabe com a dor nas costas'), SA, True),
    ('saude: diga adeus', C('Diga adeus a dor no joelho'), SA, True),
    ('saude: perca 10 kg', C('Perca 10 kg com acompanhamento'), SA, True),
    ('saude: emagreca 8 quilos', C('Emagreca 8 quilos com a nutri'), SA, True),
    ('saude: prazo no corpo', C('Resultado visivel em 30 dias'), SA, True),
    ('saude: tres sessoes', C('Resultado em tres sessoes'), SA, True),
    ('saude: primeira sessao', C('Voce sente a diferenca na primeira sessao'), SA, None),  # lacuna conhecida, ambigua demais pra barrar
    ('saude: apague as rugas', C('Apague as rugas da testa'), SA, True),
    ('saude: nicho estetica nao vira saude', C('Isso cura a acne'), {'nicho': 'estetica'}, True),
    ('saude: nicho academia nao vira saude', C('Isso cura a dor nas costas'), {'nicho': 'academia'}, True),
    # ---------- ATRIBUTO pessoal (gancho) ----------
    ('atributo: se olha no espelho', G('Voce se olha no espelho e nao gosta do que ve?'), {}, True),
    ('atributo: cansada de esconder a barriga', G('Cansada de esconder a barriga?'), {}, True),
    ('atributo: vergonha do corpo', G('Tem vergonha do seu corpo na praia?'), {}, True),
    ('atributo: sente dor no joelho', G('Sente dor no joelho quando agacha?'), {}, True),
    ('atributo: tem diabetes', G('Tem diabetes e nao sabe o que comer?'), {}, True),
    ('atributo: sofre de insonia', G('Sofre de insonia toda noite?'), {}, True),
    ('atributo: voce tem celulite', G('Voce tem celulite na coxa?'), {}, True),
    ('atributo: sua barriga', G('Sua barriga nao vai embora?'), {}, True),
    # ---------- WHATSAPP escrito errado ----------
    ('zap: zapp', C('Me chama no zapp'), {}, True),
    ('zap: zaap', C('Me chama no zaap'), {}, True),
    ('zap: whats', C('Me chama no whats'), {}, True),
    ('zap: wpp', C('Me chama no wpp'), {}, True),
    ('zap: zap-zap', C('Me chama no zap-zap'), {}, True),
    ('zap: whats na tela', {'headline_tela': 'Chama no whats'}, {}, True),
    # ---------- IDADE e SEXO ----------
    ('idade: quarenta anos', C('Se voce tem quarenta anos e quer treinar'), {}, True),
    ('idade: depois dos cinquenta', C('Pra quem passou dos cinquenta'), {}, True),
    ('idade: na casa dos 40', C('Voce na casa dos 40 e sem tempo pra treinar'), {}, True),
    ('idade: com mais de 40 anos', C('Com mais de 40 anos e sem tempo pra treinar?'), {}, True),
    ('idade: maiores de 40', C('Turma para maiores de 40'), {}, True),
    ('idade: terceira idade', C('Treino pra terceira idade'), {}, True),
    ('sexo: mae', C('Voce que e mae e nao tem tempo pra treinar'), {}, True),
    ('sexo: gestante', C('Treino seguro pra gestante'), {}, True),
    ('sexo: so pra elas', C('Academia so pra elas'), {}, True),
    ('sexo: senhora', C('A senhora que quer voltar a treinar'), {}, None),  # lacuna conhecida, ambigua demais pra barrar
    # ---------- TEXTO INOCENTE que deve PASSAR ----------
    ('passa: 2 mil matriculas', T('Dono de academia: 2 mil matriculas por ano'), {}, False),
    ('passa: mais de 1 mil avaliacoes fisicas', T('Dono de academia: mais de 1 mil avaliacoes fisicas feitas'), {}, False),
    ('passa: 3 mil novos alunos', T('Dono de academia: 3 mil novos alunos na rede'), {}, False),
    ('passa: 5 mil donos de academia', T('Dono de academia: 5 mil donos de academia usam a avaliacao fisica'), {}, False),
    ('passa: 10 mil veiculos protegidos (titulo)', T('Associado: 10 mil veiculos na associacao'), {'publico': ['associado'], 'servico': []}, False),
    ('passa: plano de 12 meses', T('Dono de academia: plano de 12 meses'), {}, False),
    ('passa: plano de 12 meses para iniciantes', T('Academia: plano de 12 meses para iniciantes'), {}, False),
    ('passa: aula de 45 minutos', T('Academia: aula de 45 minutos com avaliacao fisica'), {}, False),
    ('passa: segunda a sexta', T('Academia aberta de segunda a sexta com avaliacao fisica'), {}, False),
    ('passa: de segunda ate sexta', T('Academia aberta de segunda ate sexta com avaliacao fisica'), {}, False),
    ('passa: em 15 anos de mercado', T('Dono de academia: em 15 anos de mercado vi esse erro na avaliacao fisica'), {}, False),
    ('passa: 100% online', T('Dono de academia: avaliacao fisica 100% online'), {}, False),
    ('passa: ganhe 1 hora', T('Dono de academia: ganhe 1 hora por dia com a avaliacao fisica'), {}, False),
    ('passa: ganhou 5 alunos (corpo so aviso)', C('A academia ganhou 5 alunos'), {}, False),
    ('passa: sem compromisso', {'cta': 'Toca no botao e chama a gente no WhatsApp pra uma conversa sem compromisso'}, {}, False),
    ('passa: contagem de alunos corpo', C('Mais de 3 mil alunos ja passaram pela avaliacao'), {}, False),
    ('passa: academia passou dos 80 alunos', C('Quando a academia passou dos 80 alunos, a recepcao travou'), {}, False),
    ('passa: depois dos 30 dias de plano', C('Depois dos 30 dias de plano o aluno pede a reavaliacao'), {}, False),
    ('passa: a academia tem 15 anos', C('A academia tem 15 anos e nunca teve recepcao assim'), {}, False),
    ('passa: depois de 15 anos dando aula', C('Depois de 15 anos dando aula eu entendi o erro'), {}, False),
    ('passa: 50+ alunos', C('Ja sao 50+ alunos com avaliacao fisica'), {}, False),
    ('passa: 15+ anos de experiencia', C('Sao 15+ anos de experiencia'), {}, False),
    ('passa: 20+ medidas', C('A avaliacao fisica tira 20+ medidas'), {}, False),
    ('passa: menina dos olhos', C('A avaliacao fisica e a menina dos olhos da academia'), {}, False),
    ('passa: marca Clinica da Mulher', C('Na Clinica da Mulher a avaliacao fisica e feita por fisioterapeuta'), {'produto': ['Clinica da Mulher']}, False),
    ('passa: garantia de bom atendimento', C('A garantia de que voce vai ser bem atendido'), {}, True),  # decisao: barrar e o certo
    ('passa: aluno sedentario (B2B)', T('Dono de academia: o aluno sedentario some na terceira semana'), {}, False),
    ('passa: paciente com dor (B2B)', T('Fisioterapeuta: paciente com dor que nao volta'), {'publico': ['fisioterapeuta'], 'servico': []}, False),
    ('passa: servico tratamento de flacidez', T('Estetica facial: tratamento de flacidez'), {'publico': ['estetica facial'], 'servico': []}, False),
    ('barra: flacidez no titulo mesmo declarada como condicao (politica da Meta)', T('Flacidez no rosto? Bioestimulador'), {'publico': ['estetica'], 'condicao': ['flacidez'], 'servico': []}, True),
    ('passa: nicho restrito abi x abismo', {'headline_tela': 'O abismo entre o amador e o profissional'}, {'nicho_restrito': ['abi']}, False),
    # ---------- VEICULAR ----------
    ('veic: cobertos na mesma frase do regulamento', C('Roubo e furto cobertos conforme o regulamento da associacao.'), VE, True),
    ('veic: claim com ! antes do disclaimer', C('Roubo e furto cobertos! Carro reserva na hora!' + DISC), VE, True),
    ('veic: claim em linhas sem ponto', C('Roubo e furto cobertos\nCarro reserva na hora\n' + DISC), VE, True),
    ('veic: inclusos', C('Roubo e furto inclusos no plano.' + DISC), VE, True),
    ('veic: protegido contra', C('Seu carro protegido contra roubo e furto.' + DISC), VE, True),
    ('veic: 100% da FIPE', C('Indenizacao de 100% da tabela FIPE.' + DISC), VE, True),
    # ---------- ESCRITA ----------
    ('escrita: facebook minusculo', C('Anuncio no facebook'), {}, True),
    ('escrita: travessao duplo hifen', C('Sua academia -- cheia'), {}, True),
]

def main():
    so_falhas = len(sys.argv) > 2
    falhas = 0
    for nome, campos, lt, esp in [x for x in CASOS if x[3] is not None]:
        b, a = rodar(campos, lt)
        ok = bool(b) == esp
        if not ok: falhas += 1
        if not ok or not so_falhas:
            tag = 'OK   ' if ok else ('FN   ' if esp else 'FP   ')
            print(f'{tag} {nome} | barrado={b} | avisos={a}')
    n = len([x for x in CASOS if x[3] is not None])
    print(f'\n{n - falhas} de {n} certos, {falhas} falhas ({len(CASOS) - n} lacunas conhecidas fora da conta)')
    return 1 if falhas else 0

if __name__ == '__main__':
    sys.exit(main())
