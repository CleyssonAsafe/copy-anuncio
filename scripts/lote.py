#!/usr/bin/env python3
"""Lote de anuncios: modelo, conferencia das regras da casa, multiplicacao por pecas e ficha de entrega.

uso:
  lote.py modelo                         imprime um lote.json de exemplo pra copiar e preencher
  lote.py checar   lote.json             confere cada criativo, as pecas e o lote. Sai com erro se tiver BARRADO
  lote.py combinar lote.json [--max N]   monta variacoes dentro de cada angulo trocando H (gancho), B (corpo)
                                         e C (CTA), cada uma diferente das outras em pelo menos 2 pecas
  lote.py ficha    lote.json [saida.md]  ficha de entrega com semaforo, avisos, legenda das pecas e placar.
                                         Recusa se o checar tiver BARRADO (--forcar so pra rascunho)

Campos do lote.json:
  cliente         nome da marca ou Nome Sobrenome
  destino         whatsapp | formulario | site | vsl | venda_direta
                  (site e vsl que levam pra conversa seguem a regra do servico: sem preco, vaga, bonus)
  tipo            leva (padrao: cada criativo com angulo e dor proprios) | variacoes (do vencedor, com ok do Cleysson)
  publico         termos que contam como citar o publico no titulo, ex ["dono de academia", "academia"]
  condicao        opcional, termos da condicao que tambem segmentam, ex ["dente torto", "dentadura"]
  servico         o que o lead vem buscar, ex ["avaliacao fisica", "plano anual"]. No whatsapp aparece no titulo ou no gancho
  produto         nomes do produto, metodo ou marca que NAO podem ir no titulo
  cidade          opcional, pra conferir a faixa de 4 a 6 titulos com cidade a cada 10
  nicho           "" | saude | veicular | financeiro | juridico. Academia, estetica, harmonizacao, odontologia, nutricao,
                  fisioterapia, psicologia e medicina contam como saude
  profissional    saude (menos academia): nome completo e registro, ex "Dra. Ana Exemplo, CRO 00000". O registro aparece na peca
  plataforma      meta (padrao) | google. No Google barra emoji, caixa alta, pontuacao repetida e telefone
  nicho_restrito  palavras e girias que nao podem aparecer no que fica escrito na Meta, ex ["poker", "torneio"]
  pecas           opcional. Por angulo {"A1": {"H1": "...", "B1": "...", "C1": "..."}} ou plano {"H1": ...}
  criativos       lista. Cada um declara: id, nivel, angulo, formato, estrutura, prova, objecao, mecanismo, dor,
                  gancho, headline_tela, corpo, cta, titulo_meta, origem (🟢 do material do cliente, 🟡 mexido,
                  🔴 meu) e origem_motivo (obrigatorio no 🟡 e no 🔴).
                  Opcionais: pecas "A1-H2-B1-C1", oferta_liberada true (so com oferta REAL liberada)
"""
import json, re, sys, itertools, unicodedata

OBRIGATORIOS = ['nivel', 'angulo', 'formato', 'estrutura', 'prova', 'objecao', 'mecanismo', 'dor',
                'gancho', 'headline_tela', 'corpo', 'cta', 'titulo_meta']
TEXTOS = ['gancho', 'headline_tela', 'corpo', 'cta', 'titulo_meta']
ESCRITO_NA_META = ['titulo_meta', 'headline_tela', 'cta']
DESTINOS = ('whatsapp', 'formulario', 'site', 'vsl', 'venda_direta')
CONVERSA = ('whatsapp', 'formulario', 'site', 'vsl')
PH = '<preencher>'

MODELO = {
    "cliente": "Nome da marca",
    "destino": "whatsapp",
    "tipo": "leva",
    "publico": ["dono de academia", "academia"],
    "condicao": [],
    "servico": ["gestao de trafego"],
    "produto": ["Nome do metodo"],
    "cidade": "",
    "nicho": "",
    "profissional": "",
    "plataforma": "meta",
    "nicho_restrito": [],
    "pecas": {"A1": {"H1": PH, "H2": PH, "B1": PH, "B2": PH, "C1": PH}},
    "criativos": [{
        "id": "01",
        "nivel": "Consciente do produto",
        "angulo": "44 - Estudo de caso",
        "formato": "15 - Caixinha de pergunta",
        "estrutura": "gancho credibilidade + objecao, beneficio funcional + dimensional, mecanismo, CTA com motivo",
        "prova": "Demonstracao do processo",
        "objecao": "Nao tenho tempo",
        "mecanismo": PH,
        "dor": PH,
        "gancho": PH,
        "headline_tela": PH,
        "corpo": PH,
        "cta": "Toca no botao e chama a gente no WhatsApp pra falar de " + PH,
        "titulo_meta": PH,
        "pecas": "A1-H1-B1-C1",
        "origem": "🔴",
        "origem_motivo": "de onde saiu a ideia (no 🟡: qual regra obrigou a mexer)"
    }]
}

def norm(s):
    if isinstance(s, list):
        s = ' '.join(map(str, s))
    s = '' if s is None else str(s)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', s.lower()).strip()

def achar(rx, s):
    m = re.search(rx, norm(s), re.M)
    return m.group(0) if m else None

def chave(t):
    return re.sub(r' +', ' ', re.sub(r'[^a-z0-9 ]', ' ', norm(t))).strip()

def lista(v):
    if isinstance(v, str):
        v = [v]
    return [norm(x) for x in (v or []) if norm(x)]

def termo(p):
    return r'\b' + re.escape(p) + r's?\b'

NUM = (r'(\d+|(vinte|trinta|quarenta|cinquenta|sessenta|setenta|oitenta|noventa)( e (um|uma|dois|duas|tres|quatro|cinco|seis|sete|oito|nove))?'
       r'|cem|cento e \w+|um|uma|dois|duas|tres|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|treze|quatorze|catorze|quinze|dezesseis|dezessete|dezoito|dezenove|poucos|poucas)')
CONTAGEM = (r'((novos|novas|ativos|ativas|felizes|satisfeitos) )?(alunos|clientes|pacientes|pessoas|seguidores|empresas|academias|vidas|atendimentos|consultas|cirurgias|implantes|procedimentos|metros|m2|km|visualizacoes|views|alunas|familias|carros|associados'
            r'|matriculas|matriculados|avaliacoes|donos|donas|profissionais|veiculos|motos|leads|inscritos|downloads|usuarios|membros|socios|unidades|aulas|treinos|horas)')
RENDA = (r'r\$|\b(\d+([.,]\d+)?|dois|tres|cinco|dez|vinte|trinta|quarenta|cinquenta|sessenta|setenta|oitenta|noventa|cem|duzentos|trezentos|quinhentos) ?(mil|k|mi|milhao|milhoes)\b(?! ' + CONTAGEM + r')'
         r'|\bfatur(e|a|ar|ou|ei|amos|ando|ara|aram|aria)\b|\b(6|7|8|seis|sete|oito) digitos\b|\bmilhao\b|\bmilionari\w*'
         r'|\bsalario\b|\blucr(ar|e|ando|ou|ei|amos|aram)\b|\blucrativ\w*|\bganh(e|ar|ou|ei|amos|a|ando)\b( \w+){0,3} (\d+(?! ?(h|hs|horas?|min|minutos?|dias?|semanas?|meses|anos?|kg|quilos?|cm|pontos?|vezes)\b)|dinheiro|grana|reais|r\$)'
         r'|\b(aument|turbin|explod|escal)\w* (o |a |os |as |seu |sua |seus |suas )?(faturamento|lucro|receita|renda|ganhos)\b|\broi (de )?\d'
         r'|\brenda (extra|passiva|mensal|de \d)|\b(mais|nova|segunda) renda\b|\bmais (dinheiro|grana|lucro|faturamento|receita)\b|\bretorno de \d')
RENDA_TEMA = r'\brenda\b|\blucro\b|\bfaturamento\b|\bretorno\b|\bdinheiro\b|\bgrana\b'
PRAZO = (r'\b(em|dentro de|nos proximos|nas proximas)( ate| apenas| so| somente| menos de)? ' + NUM + r' ?(d|dias?|semanas?|mes|meses|anos?)\b'
         r'|(?<!de )\b\d+ (dias|semanas|meses) (pra|para|ate)\b|\bno primeiro (mes|ano)\b|\bna primeira semana\b'
         r'|\bate (amanha|sexta|segunda|o verao)\b|\b(ate|antes d[oe]) (o |a )?(fim|final) d[oa] (mes|semana|ano)\b'
         r'|\b(ate( o)?|antes d[oe]) (janeiro|fevereiro|marco|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro|natal|carnaval|verao)\b'
         r'|\bainda n?(est|ess)[ea] (mes|semana|ano)\b|\bem questao de (dias|semanas|meses)\b|\bda noite (pro|para o) dia\b'
         r'|\bno maximo ' + NUM + r' ?(dias?|semanas?|mes|meses)\b')
PRAZO_CURTO = r'\bem (ate |apenas |so |menos de )?' + NUM + r' ?(h|hs|horas?|min|minutos?)\b'
CONSUMO = r'\b(entenda|veja|assista|aprenda|descubra|explico|mostro|treino|aula|video|leitura)\b[^.?!]{0,25}\bem \d+ ?(min|minutos?|segundos?|s)\b'
PROMESSA = (r'\bgarant\w*|\bsem riscos?\b|\b(risco zero|zero risco)\b|\bresultado (certo|garantido|assegurado)\b'
            r'|\b(sucesso|retorno) (certo|garantido|assegurado)\b|\b100 ?%(?! ?(online|digital|presencial|climatizad|personalizad|natural|nacional|vegan|brasileir|individual|pratic|ao vivo))|\b100 por cento\b|\bcom certeza\b'
            r'|\bvoce vai (ganhar|conseguir|faturar|lotar|vender|encher|dobrar|lucrar|emagrecer|perder|curar|triplicar|ter(?! (que|de)\b)|sair|conquistar|alcancar|atingir|resolver|fechar)\b'
            r'|(?<!nao )\bvai (lotar|encher|bombar|explodir|dobrar|triplicar)\b|\binfaliv\w*|\bnao tem como (dar errado|falhar)\b|\bcerteza de (resultado|sucesso|retorno|sala|agenda)\b'
            r'|\b(\d+ ?x|(duas|tres|quatro|cinco|dez|\d+) vezes) mais (alunos|clientes|pacientes|matriculas|vendas|leads|agendamentos|faturamento|lucro|resultados?)\b'
            r'|\b(dobr|tripl|quadruplic|multiplic)\w*( \w+){0,4} (clientes|pacientes|alunos|matriculas|agenda|agendamentos|vendas|faturamento|receita|renda|lucro|leads|contratos|resultados?)\b')
OFERTA = (r'r\$|\bdesconto\b|\bbonus\b|\bgratis\b|\bgratuit[oa]s?\b|\bde graca\b|\bsem custo\b|\b\d+ ?reais\b'
          r'|\b\d+ ?% ?(off|de desconto)|\boff\b|\bso hoje\b|\bso (esta|essa) semana\b|\bso (este|esse) mes\b'
          r'|\bacaba (hoje|amanha|segunda|terca|quarta|quinta|sexta|sabado|domingo)\b|\bsem taxa\b|\bisencao\b'
          r'|\bgarant\w*|\bdinheiro de volta\b|\bdevolv\w* (seu|o) (dinheiro|investimento)\b'
          r'|\b(ultimas|poucas|restam( \d+)?|so \d+|apenas \d+) vagas?\b|\bvagas? (limitadas|abertas|restantes)\b'
          r'|\bultim[oa]s? (unidades?|chance|dias? de|horas? de|vagas?)\b|\bpromocao (de|do|da|relampago|especial)\b'
          r'|\bpreco (especial|promocional|de lancamento|cheio)\b|\bpor (apenas|so) \d|\bprimeira (aula|semana|consulta|avaliacao) (gratis|gratuita|de graca)\b'
          r'|\bcondic(ao|oes) (especial|especiais|exclusiva|exclusivas|imperdivel|unica|de lancamento)\b|\bvalor (especial|promocional|de lancamento|exclusivo|imperdivel)\b'
          r'|\b(taxa|matricula|adesao|entrada|anuidade|mensalidade)s? (zero|isenta|gratis|gratuita|free|de graca)\b|\bzero (de )?(taxa|matricula|adesao|entrada|juros)\b|\bisent[oa]s? d[ae] (taxa|matricula|adesao|mensalidade)\b'
          r'|\b(experimente|teste|treine|use|comece|conheca)\w* sem pagar\b|\bnao (custa|cobra|cobramos) nada\b|\bcusto zero\b|\bzero reais\b'
          r'|\bpor conta da casa\b|\bcortesia\b|\bbrindes?\b|\bde presente\b|\bsem juros\b|\b\d+ ?x de (r\$|\d+,\d{2}\b)|\bparcel\w* em (ate )?\d'
          r'|\ba partir de (r\$ ?\d|\d+,\d{2}\b|\d+ reais)|\b\d+,\d{2} ?(/ ?|por |ao |no )(mes|dia|semana|ano)\b|\bmensalidade de \d|\b(em|na) promocao\b'
          r'|\bmetade do (preco|valor)\b|\bblack friday\b|\bcupo(m|ns)\b|\beconomiz\w* (ate )?(r\$|\d+ ?%|\d+ reais)|\b\d+ ?% mais barato\b'
          r'|\b(so|apenas|somente) (pr[oa]s|para [oa]s|[oa]s) \d+ primeir[oa]s\b|\bultima turma (do ano|do semestre|aberta)\b|\bturma (fechando|encerrando|quase (cheia|fechada|lotada))\b'
          r'|\b(inscricoes|matriculas|vagas) (encerram|fecham|acabam|terminam)\b|\b(encerra|termina)m? (hoje|amanha|segunda|terca|quarta|quinta|sexta|sabado|domingo)\b')
ZAP = r'\bza+p+(s|zap|zinho|inho|e)?\b|\bwhats\b|\bwpp\b|\bwats\b'
TU = r'\b(tu|teu|tua|teus|tuas|contigo)\b'
FB = r'\bfb\b|\bfacebooks\b'
TRAVESSAO = r'[\u2014\u2015]|(?:^|\s)–|–(?:\s|$)|(?:^|\s)--(?:\s|$)'
ATRIBUTO = (r'\b(acima do peso|sobrepeso|obes[oa]s?|gordinh[oa]s?|flacid\w*|sedentari[oa]s?|calv[oa]s?|careca)\b'
            r'|\bcom (dor|diabetes|ansiedade|depressao|celulite|estrias|insonia)\b|\bvoce (esta|e|anda|vive) (gord|acima|doente|ansios|deprimid|cansad|sozinh)'
            r'|\bse olha no espelho\b|\bvergonha d[oae] (seu |sua )?(corpo|barriga|peso|pele)\b|\bcansad[oa] de (esconder|se esconder|se olhar)\b'
            r'|\b(sente|sofre( de| com)?|convive com|luta contra) (dor|dores|diabetes|ansiedade|depressao|insonia|enxaqueca|obesidade|celulite|estrias|flacidez|calvicie)\b'
            r'|\btem (diabetes|celulite|estrias|flacidez|calvicie|ansiedade|depressao|insonia|hipertensao|papada)\b|\bsua (barriga|papada|celulite|flacidez|calvicie|gordura|ansiedade|depressao|acne)\b')
IDADE_N = r'(\d{2}|(vinte|trinta|quarenta|cinquenta|sessenta|setenta|oitenta)( e (um|dois|tres|quatro|cinco|seis|sete|oito|nove))?)'
IDADE = (r'\b(tem|tenho|aos|apos os|depois dos|acima dos|passou dos|mais de|acima de|depois de|maiores de|na casa dos|chegou aos) ' + IDADE_N + r' anos\b'
         r'|\b(aos|apos os|depois dos|acima dos|passou dos|na casa dos|maiores de|chegou aos|a partir dos) ' + IDADE_N + r'\b|\b\d{2} e poucos\b|\b\d{2} ?\+|\bterceira idade\b|\bmelhor idade\b|\bidos[oa]s\b')
SEXO = r'\bmulher(es)?\b|\bhom(em|ens)\b|\bmeninas?\b(?! dos olhos)|\brapaz(es)?\b|\b(voce|vc) (que )?(e )?(mae|gestante|gravida)\b|\bmaes que\b|\bgestantes?\b|\bgravidas?\b|\bso (pra|para) elas\b|\bpublico (feminino|masculino)\b|\bmasculin\w*|\bfeminin\w*'
UNIDADE = r'^\s*(' + CONTAGEM + r'|dias|semanas|meses|minutos|kg|quilos|medidas|pontos|graus|reais|mil|%|exercicios|vagas|cm)\b'

def idade_sexo(v, marcas=()):
    """idade ou sexo de quem ve. Pula tempo de experiencia, tipo "ha mais de 15 anos de mercado" """
    t = norm(v)
    for w in marcas:
        t = re.sub(r'\b' + re.escape(w) + r'\b', ' ', t)
    m = re.search(SEXO, t)
    if m:
        return m.group(0)
    for m in re.finditer(IDADE, t):
        antes, depois = t[max(0, m.start() - 25):m.start()], t[m.end():m.end() + 25]
        if re.search(r'\b(ultimos|ha|faz|desde|durante|por)\s*(mais de|quase|uns)?\s*$', antes):
            continue
        if re.search(r'\b(academia|clinica|empresa|loja|marca|escola|studio|estudio|consultorio|associacao|negocio|unidade|rede|franquia)( \w+)?\s*(com\s*)?(mais de|quase|uns)?\s*$', antes):
            continue
        if re.search(r'^\s*(anos? )?(de (experiencia|mercado|casa|estrada|profissao|clinica|atuacao|historia|tradicao)|atend|no mercado|trabalh|ajud|cuidando|\w+ndo\b)', depois):
            continue
        if re.search(UNIDADE, depois):
            continue
        return m.group(0)
    return None
NICHO_SAUDE = ('academia', 'estetica', 'nutricao', 'avaliacao fisica', 'odontologia', 'odonto', 'fisioterapia', 'clinica', 'medicina', 'psicologia',
               'harmonizacao', 'harmonizacao facial', 'dermatologia', 'nutri')
COM_REGISTRO = ('estetica', 'nutricao', 'odontologia', 'odonto', 'fisioterapia', 'clinica', 'medicina', 'psicologia', 'harmonizacao',
                'harmonizacao facial', 'dermatologia', 'nutri')
APARENCIA = (r'\b(rugas?|linhas? de expressao|olheiras?|papada|bigode chines|sulcos?|pes de galinha|manchas?( no rosto| na pele)?|queixo duplo'
             r'|bolsas? (nos|embaixo dos) olhos|labios finos|rosto (cansado|caido|flacido|envelhecido)|pele (flacida|manchada|oleosa|envelhecida))\b')
ANTES_DEPOIS = r'\bantes ?(e|x|/) ?depois\b'
REMEDIO = r'\b(botox|toxina botulinica|dysport|xeomin|ozempic|mounjaro|semaglutida|tirzepatida|saxenda|wegovy)\b'
SAUDE_OK = (r'\bvoce vai (falar|conversar|ser atendid\w*|receber|tirar|marcar|agendar|escolher)\b|\bresolv\w* (o horario|a duvida|sua duvida|suas duvidas|o agendamento)\b'
            r'|\belimin\w* (a duvida|as duvidas)\b|\bnao (resolve|resolvem|cura|curam|elimina|eliminam|acaba com)\b')
NICHOS = ('', 'saude', 'regulado', 'veicular', 'financeiro', 'juridico') + NICHO_SAUDE
SAUDE = (r'\bcur(a|ar|ou|ado|ada)\b|\bresolv(e|er|emos)\b|\btrat(a|ar) na raiz\b|\belimin(a|ar|e|amos)\b|\bvoce vai\b|\b(\d+|duas|tres|quatro|cinco|seis|sete|oito|dez|doze) sessoes\b|\b(sessao unica|unica sessao|(numa|em uma|uma) unica sessao)\b'
         r'|\b(acabe|acabamos|acabar) com\b|\bacaba com (a |as |o |os |sua |seu )?(dor|dores|celulite|flacidez|rugas|manchas|gordura|acne|estrias|ansiedade|insonia|enxaqueca)\b|\bdiga adeus\b|\bnunca mais (sinta|sentir|tenha|ter)\b|\brejuvene\w*( \w+){0,2} ' + NUM + r' anos\b|\b' + NUM + r' anos mais (jovem|nova|novo)\b'
         r'|\b(perc|perd|emagre|elimin|sec|queim)\w* (ate )?' + NUM + r' ?(kg|quilos?|cm|centimetros|medidas|manequins?)\b|\b(apag|remov|sum)\w* (com )?(as |os |a |o )?(rugas|manchas|estrias|celulite|flacidez|acne|espinhas|olheiras|gordura)\b')
VEICULAR = (r'\bcobert\w*|\bcarro reserva\b|\ba gente (resolve|da um jeito)\b|\bnao fica a pe\b|\bsempre (cobre|resolve)\b'
            r'|\binclus[oa]s?\b|\bprotegid[oa]s? contra\b|\b100 ?% da (tabela )?fipe\b|\b(guincho|reboque) ilimitad[oa]\b')
MULETAS = [r'\bnao e (so|apenas)\b[^.]*\b(e|mas)\b', r'\bnao e \w+( \w+)?, e \w+', r'\bjornada\b', r'\btransform(e|a|ar)\b', r'\bdesbloque', r'\bo futuro d',
           r'\brevolucion', r'\bincrivel\b', r'\bpoderos[oa]\b', r'\bpotencializ', r'\balavanc(ar|e)\b']

def grupos_de_pecas(lote):
    p = lote.get('pecas') or {}
    if not isinstance(p, dict):
        return {}
    if p and all(isinstance(v, dict) for v in p.values()):
        return {g: {k: str(v) for k, v in d.items()} for g, d in p.items()}
    return {'A': {k: str(v) for k, v in p.items()}} if p else {}

def codigo_pecas(c):
    v = c.get('pecas')
    if not v:
        return None
    partes = v if isinstance(v, list) else re.split(r'[-_ ]+', str(v))
    partes = [str(x).strip().upper() for x in partes if str(x).strip()]
    g = next((x for x in partes if x.startswith('A')), 'A')
    return g, [x for x in partes if not x.startswith('A')]

def texto_regras(campo, v, lote, barr, avis):
    """regras de escrita que valem pra qualquer texto: zap, tu, travessao, FB, nicho restrito, muleta"""
    if achar(ZAP, v): barr.append(f'{campo}: escreveu "{achar(ZAP, v)}". E WhatsApp, escrito inteiro, nunca zap')
    if re.search(TRAVESSAO, str(v), re.M): barr.append(f'{campo}: travessao')
    if achar(TU, v): barr.append(f'{campo}: usa "{achar(TU, v)}", e voce, seu, sua')
    if achar(FB, v) or re.search(r'\bfacebook', ' '.join(map(str, v)) if isinstance(v, list) else str(v)): barr.append(f'{campo}: "FB" ou "Facebooks". E Facebook, com F maiusculo, nunca plural nem verbo')
    for w in lista(lote.get('nicho_restrito')):
        if re.search(r'\b' + re.escape(w) + (r'(s|es)?\b' if len(w) <= 4 else ''), norm(v)):
            if campo in ESCRITO_NA_META:
                barr.append(f'{campo}: palavra do nicho restrito "{w}". Nada do nicho no que fica escrito na Meta')
            else:
                avis.append(f'{campo}: palavra do nicho restrito "{w}". So pode falado no audio, avisar o risco')
    for m in MULETAS:
        if achar(m, v):
            avis.append(f'{campo}: muleta de IA "{achar(m, v)}"'); break

def atributo(v, rx=ATRIBUTO):
    """ATRIBUTO de quem ve. Pula terceiro (aluno, paciente, cliente) e nome de tratamento ("tratamento de flacidez")"""
    t = norm(v)
    for m in re.finditer(rx, t):
        antes = t[:m.start()]
        if re.search(r'(?<!voce )(?<!voce, )\b(alun[oa]s?|pacientes?|clientes?|associad[oa]s?|leads?)\b[^.?!,]{0,12}$', antes):
            continue
        if re.search(r'\b(tratamentos?|protocolos?|procedimentos?|tecnicas?|terapias?|cirurgias?)( \w+)? (de|da|do|para|contra) $', antes):
            continue
        return m.group(0)
    return None

def prazo(t):
    """PRAZO pulando tempo de experiencia ("em 15 anos de mercado") e horario ("de segunda ate sexta")"""
    for m in re.finditer(PRAZO, t):
        if re.search(r'^\s*(de (experiencia|mercado|casa|estrada|profissao|clinica|atuacao|historia|tradicao)|atend|no mercado|trabalh)', t[m.end():]):
            continue
        if re.search(r'\bde (segunda|terca|quarta|quinta|sexta|sabado|domingo)( feira)? $', t[:m.start()]):
            continue
        return m.group(0)
    return None

def checar_criativo(c, lote):
    barr, avis = [], []
    destino = norm(lote.get('destino')).replace(' ', '_')
    nicho_orig = norm(lote.get('nicho'))
    nicho = nicho_orig or ('regulado' if lote.get('regulado') else '')
    if nicho in NICHO_SAUDE: nicho = 'saude'
    falta = [k for k in OBRIGATORIOS if not norm(c.get(k))]
    if falta: barr.append('falta declarar: ' + ', '.join(falta))
    if any(PH in str(c.get(k, '')) for k in OBRIGATORIOS) or norm(c.get('titulo_meta')).endswith('...'):
        barr.append('texto do modelo nao foi preenchido (' + PH + ')')
    origem = str(c.get('origem', '')).strip()
    if origem not in ('🟢', '🟡', '🔴'):
        barr.append('falta o semaforo de origem (🟢 🟡 🔴)')
    elif origem in ('🟡', '🔴') and not norm(c.get('origem_motivo')):
        barr.append(f'origem {origem} sem origem_motivo. No 🟡 dizer qual regra obrigou, no 🔴 de onde saiu a ideia')

    t = c.get('titulo_meta', '')
    if norm(t):
        tl = re.sub(CONSUMO, ' ', norm(t))
        if achar(r'\bmentor(i\w*|ad[oa]s?|and[oa]s?)\b', t): barr.append('titulo cita "mentoria"')
        x = achar(RENDA, t)
        if x: barr.append(f'titulo com renda ou dinheiro como resultado ("{x}")')
        elif achar(RENDA_TEMA, t): avis.append(f'titulo fala de "{achar(RENDA_TEMA, t)}". Pode como dor dita como fato, nunca como promessa')
        x = prazo(tl)
        if x: barr.append(f'titulo com prazo ("{x}")')
        elif achar(PRAZO_CURTO, tl): avis.append(f'titulo com tempo ("{achar(PRAZO_CURTO, tl)}"). Se for prazo de resultado, tirar')
        x = achar(PROMESSA, t)
        if x: barr.append(f'titulo com promessa ("{x}")')
        for p in lista(lote.get('produto')):
            if re.search(termo(p), norm(t)): barr.append(f'titulo cita o nome do produto ou da marca "{p}". O titulo vende o resultado')
        pubs = lista(lote.get('publico')) + lista(lote.get('condicao'))
        if pubs and not any(re.search(termo(p), norm(t)) for p in pubs):
            barr.append('titulo nao cita o publico nem a condicao (' + ', '.join(pubs) + ')')
        if len(str(t)) > 60: avis.append(f'titulo longo, {len(str(t))} caracteres. Titulo e curto')
        if destino == 'whatsapp':
            serv = lista(lote.get('servico'))
            tem_serv = lambda txt: any(re.search(termo(s), norm(txt)) for s in serv)
            if serv and not tem_serv(t):
                barr.append('o servico (' + ', '.join(serv) + ') nao aparece no titulo. Lead de WhatsApp e consciencia alta: titulo, primeiro segundo e CTA')
            if serv and not tem_serv(str(c.get('gancho', '')) + ' ' + str(c.get('headline_tela', ''))):
                barr.append('o servico nao aparece no primeiro segundo (gancho ou headline de tela)')
            if serv and norm(c.get('cta')) and not tem_serv(c.get('cta')):
                barr.append('a mensagem pronta do CTA nao cita o servico')

    for campo, v in c.items():
        if campo in ('origem', 'pecas', 'oferta_liberada', 'id'):
            continue
        if isinstance(v, (str, list)) and norm(v):
            if campo in TEXTOS:
                texto_regras(campo, v, lote, barr, avis)
            elif re.search(TRAVESSAO, ' '.join(map(str, v)) if isinstance(v, list) else str(v), re.M):
                barr.append(f'{campo}: travessao')

    for campo in ('titulo_meta', 'gancho', 'headline_tela'):
        x = atributo(c.get(campo))
        if x: barr.append(f'{campo}: afirma atributo pessoal de quem ve ("{x}"). Politica da Meta')
    x = atributo(c.get('corpo'))
    if x: avis.append(f'corpo: atributo pessoal ("{x}"). Conferir que nao afirma isso de quem ve')
    publico_txt = ' '.join(lista(lote.get('publico')))
    for campo in TEXTOS:
        x = idade_sexo(c.get(campo), lista(lote.get('produto')) + lista(lote.get('cliente')))
        if x and x not in publico_txt:
            (barr if destino == 'whatsapp' else avis).append(f'{campo}: idade ou sexo na copy ("{x}")' + ('. No lead de WhatsApp nao entra' if destino == 'whatsapp' else ''))

    todo = ' '.join(norm(c.get(k)) for k in TEXTOS)
    if destino in CONVERSA:
        x = achar(OFERTA, todo)
        if x and not (c.get('oferta_liberada') is True or norm(c.get('oferta_liberada')) in ('true', 'sim')):
            barr.append(f'fala de oferta ("{x}") em servico com conversa. So com oferta REAL liberada (oferta_liberada: true)')
        x = achar(RENDA, norm(c.get('corpo')) + ' ' + norm(c.get('gancho')))
        if x: avis.append(f'corpo ou gancho fala de dinheiro ("{x}"). Sem promessa de renda, conferir')
    if destino == 'whatsapp' and norm(c.get('cta')) and not achar(r'whatsapp', c.get('cta')):
        barr.append('CTA nao manda chamar no WhatsApp')
    if destino == 'whatsapp' and achar(r'inconsciente|consciente do problema|consciente da solucao', c.get('nivel')):
        avis.append('lead de WhatsApp e consciencia ALTA (produto ou totalmente consciente). Esse nivel so com o ok do Cleysson')
    tudo = ' '.join(norm(v) for k, v in c.items() if isinstance(v, (str, list)) and k not in ('origem', 'pecas', 'id'))
    if nicho in ('saude', 'regulado'):
        limpo = re.sub(SAUDE_OK, ' ', todo)
        x = achar(SAUDE, limpo) or prazo(re.sub(CONSUMO, ' ', limpo))
        if x: barr.append(f'nicho de saude: "{x}". Trocar por "ajudo a", "trabalha para", sem prazo nem numero de sessoes')
        for campo in ('titulo_meta', 'gancho', 'headline_tela'):
            x = atributo(c.get(campo), APARENCIA)
            if x: barr.append(f'{campo}: aparencia de quem ve ("{x}"). Em estetica segmentar pelo procedimento ou pela decisao')
        x = achar(ANTES_DEPOIS, tudo)
        if x: barr.append(f'nicho de saude: "{x}". Antes e depois e proibido')
        if achar(r'depoiment', c.get('prova')) and not achar(r'resultados? (pode|podem) variar', todo):
            barr.append('prova de depoimento em saude sem o aviso "os resultados podem variar"')
        if nicho_orig == 'saude' and not norm(lote.get('profissional')):
            avis.append('nicho saude: se a peca tem profissional de saude, declare "profissional" com nome completo e registro')
        if nicho_orig in COM_REGISTRO or (nicho_orig == 'saude' and norm(lote.get('profissional'))):
            reg = re.search(r'\b(cr[a-z]{1,4}|coren|coffito)\b\D{0,6}(\d+)', norm(lote.get('profissional')))
            if not reg:
                barr.append('saude sem "profissional" com nome completo e registro no lote.json (ex "Dra. Ana Exemplo, CRO 00000")')
            elif reg.group(2) not in re.sub(r'\D+', ' ', todo).split():
                barr.append(f'o registro do profissional ({reg.group(1).upper()} {reg.group(2)}) nao aparece na tela, no corpo nem no CTA')
    x = achar(REMEDIO, tudo)
    if x: barr.append(f'nome de remedio com receita ("{x}"). Proibido no Google ate na pagina, e a Meta restringe')
    if norm(lote.get('plataforma')) == 'google':
        for campo in TEXTOS:
            v = str(c.get(campo, ''))
            if re.search(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', v): barr.append(f'{campo}: emoji no Google')
            if re.search(r'\b[A-ZÀ-Ý]{5,}\b', v): barr.append(f'{campo}: caixa alta no Google')
            if re.search(r'([!?.])\1', v): barr.append(f'{campo}: pontuacao repetida no Google')
            if re.search(r'\(?\d{2}\)? ?9?\d{4}[- ]?\d{4}', v): barr.append(f'{campo}: telefone no texto do Google')
    if destino in CONVERSA and not (c.get('oferta_liberada') is True or norm(c.get('oferta_liberada')) in ('true', 'sim')):
        n = re.match(r'\s*(\d+)', str(c.get('angulo', '')))
        if n and 54 <= int(n.group(1)) <= 69 and int(n.group(1)) not in (54, 66, 67):
            avis.append(f'angulo de Oferta ({n.group(1)}) em servico com conversa sem oferta liberada. So 54, 66 e 67 servem sem oferta real')
    if nicho == 'veicular':
        x = achar(VEICULAR, re.sub(r'\bcoberturas?(,? (carencias|limites|e|condicoes),?)* conforme o regulamento', ' ', todo))
        if x: barr.append(f'protecao veicular: "{x}" afirma cobertura ou promete resultado')
        if not achar(r'conforme o regulamento', ' '.join(norm(v) for v in c.values() if isinstance(v, str))):
            barr.append('protecao veicular sem o disclaimer "Coberturas, carencias, limites e condicoes conforme o regulamento da associacao. Consulte antes de contratar."')
    if nicho in ('financeiro', 'juridico'):
        avis.append(f'nicho {nicho}: auditar promessa e headline do kit antes de usar')

    cod = codigo_pecas(c)
    if cod:
        g, ks = cod
        grp = grupos_de_pecas(lote).get(g, {})
        faltam = [k for k in ks if k not in grp]
        if faltam: barr.append(f'pecas declaradas que nao existem em {g}: ' + ', '.join(faltam))
    return barr, avis

def checar_lote(lote):
    barr, avis = [], []
    destino = norm(lote.get('destino')).replace(' ', '_')
    if destino not in DESTINOS:
        barr.append('destino invalido: ' + repr(lote.get('destino')) + '. Use ' + ' | '.join(DESTINOS))
    if not lista(lote.get('publico')):
        barr.append('lote sem publico declarado')
    if norm(lote.get('nicho')) not in NICHOS:
        barr.append('nicho invalido: ' + repr(lote.get('nicho')) + '. Use ' + ' | '.join(n for n in NICHOS if n))
    if destino == 'whatsapp' and not lista(lote.get('servico')):
        avis.append('declare o servico em "servico" pra conferir que ele aparece no titulo ou no gancho')
    cs = lote.get('criativos') or []
    if not cs:
        barr.append('lote sem criativos')
    ids = [str(c.get('id', '')).strip() for c in cs]
    if '' in ids: barr.append('criativo sem id')
    rep = sorted({i for i in ids if i and ids.count(i) > 1})
    if rep: barr.append('id repetido: ' + ', '.join(rep))
    tit = [chave(c.get('titulo_meta')) for c in cs if chave(c.get('titulo_meta'))]
    rep = sorted({x for x in tit if tit.count(x) > 1})
    if rep: barr.append('titulos repetidos: ' + ' | '.join(rep))
    prim = [x.split(' ')[0] for x in tit]
    for w in sorted(set(prim)):
        if prim.count(w) > 3: barr.append(f'{prim.count(w)} titulos comecam com "{w}". Teto e 3, variar a forma de citar o publico')
    cid = norm(lote.get('cidade'))
    if cid and len(tit) >= 3:
        n = sum(1 for x in tit if cid in x)
        if n == len(tit): avis.append(f'cidade "{cid}" em todos os {n} titulos. Faixa da casa: 4 a 6 de cada 10, salvo regra do cliente')
        elif n / len(tit) > 0.6: avis.append(f'cidade "{cid}" em {n} de {len(tit)} titulos. Faixa da casa: 4 a 6 de cada 10')
        elif n / len(tit) < 0.4: avis.append(f'cidade "{cid}" em so {n} de {len(tit)} titulos. Faixa da casa: 4 a 6 de cada 10')
    variacao = norm(lote.get('tipo')) == 'variacoes'
    def chave_campo(c, campo):
        n = re.match(r'\s*(\d+)', str(c.get(campo, ''))) if campo == 'angulo' else None
        return ('angulo ' + n.group(1)) if n else chave(c.get(campo))
    palavras = [set(w for w in chave(c.get('dor')).split() if len(w) >= 4) for c in cs]
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            a, b = palavras[i], palavras[j]
            if a and b and chave(cs[i].get('dor')) != chave(cs[j].get('dor')) and len(a & b) / len(a | b) >= 0.5:
                avis.append(f"dor parecida nos criativos {cs[i].get('id')} e {cs[j].get('id')}. Na leva cada um tem dor propria")
    for campo in ('angulo', 'dor'):
        vals = [chave_campo(c, campo) for c in cs if chave_campo(c, campo)]
        for v in sorted(set(vals)):
            if vals.count(v) > 1:
                msg = f'{campo} "{v}" em {vals.count(v)} criativos'
                if variacao: avis.append(msg + '. Lote de variacoes do vencedor, conferir o ok do Cleysson')
                else: barr.append(msg + '. Na leva cada criativo tem angulo e dor proprios (SDSC)')
    for g, d in grupos_de_pecas(lote).items():
        for k, v in d.items():
            b, a = [], []
            texto_regras(f'peca {g}-{k}', v, lote, b, a)
            if destino in CONVERSA and achar(OFERTA, v): b.append(f'peca {g}-{k}: oferta ("{achar(OFERTA, v)}") em servico com conversa')
            if PH in v: b.append(f'peca {g}-{k}: texto do modelo nao foi preenchido')
            barr += b; avis += a
    return barr, avis

def resultado(lote):
    por = [(c, *checar_criativo(c, lote)) for c in lote.get('criativos') or []]
    return por, checar_lote(lote)

def cmd_checar(lote):
    por, (lb, la) = resultado(lote)
    total = sum(len(b) for _, b, _ in por) + len(lb)
    for c, b, a in por:
        print(f"{'❌' if b else ('⚠️ ' if a else '✅')} criativo {c.get('id', '?')} {c.get('origem', '')}")
        for x in b: print('   BARRADO  ' + x)
        for x in a: print('   aviso    ' + x)
    print(f"{'❌' if lb else ('⚠️ ' if la else '✅')} lote inteiro ({len(por)} criativos)")
    for x in lb: print('   BARRADO  ' + x)
    for x in la: print('   aviso    ' + x)
    print(f'\n{total} barrado(s). ' + ('Corrigir antes de entregar.' if total else 'Pode seguir pro critico e pra entrega.'))
    return 1 if total else 0

def cmd_combinar(lote, maxn):
    gs = grupos_de_pecas(lote)
    if not gs:
        sys.exit('o lote nao tem pecas. Formato: "pecas": {"A1": {"H1": "...", "B1": "...", "C1": "..."}}')
    usados = set()
    for c in lote.get('criativos') or []:
        cod = codigo_pecas(c)
        if cod: usados.add((cod[0], tuple(sorted(cod[1]))))
    for g, p in gs.items():
        grupos = [sorted(k for k in p if k.upper().startswith(l)) for l in 'HBC']
        if not all(grupos):
            print(f'{g}: precisa de pelo menos um H, um B e um C. Pulado.\n'); continue
        todas = [x for x in itertools.product(*grupos) if (g, tuple(sorted(x))) not in usados]
        escolha = []
        for combo in todas:
            if len(escolha) >= maxn: break
            if all(sum(a != b for a, b in zip(combo, e)) >= 2 for e in escolha):
                escolha.append(combo)
        print(f'{g}: {len(todas)} combinacoes novas, {len(escolha)} que mudam pelo menos 2 pecas entre si' +
              (f' (pediu {maxn}, pra ter mais acrescente H, B ou C)' if len(escolha) < maxn else '') + '\n')
        for i, combo in enumerate(escolha, 1):
            print(f'{i:02d}  {g}-{"-".join(combo)}')
            for k in combo: print(f'    {k}: {p[k]}')
        print()
    return 0

def cmd_ficha(lote, saida):
    por, (lb, la) = resultado(lote)
    gs = grupos_de_pecas(lote)
    L = [f"# Lote de anuncios: {lote.get('cliente', '')}", '',
         f"Destino: {lote.get('destino', '')}. Publico: {', '.join(lote.get('publico') or [])}." +
         (f" Servico: {', '.join(lote.get('servico') or [])}." if lote.get('servico') else ''), '']
    placar = {'🟢': 0, '🟡': 0, '🔴': 0}
    for c, b, a in por:
        o = str(c.get('origem', '')).strip()
        if o in placar: placar[o] += 1
        L += [f"## Criativo {c.get('id', '')} {o}", '']
        if c.get('origem_motivo'): L.append(f"- **Origem:** {o} {c['origem_motivo']}")
        L += [f"- **Nivel:** {c.get('nivel', '')}", f"- **Angulo:** {c.get('angulo', '')}", f"- **Formato:** {c.get('formato', '')}",
              f"- **Dor:** {c.get('dor', '')}", f"- **Estrutura:** {c.get('estrutura', '')}", f"- **Prova:** {c.get('prova', '')}",
              f"- **Objecao:** {c.get('objecao', '')}", f"- **Mecanismo:** {c.get('mecanismo', '')}"]
        cod = codigo_pecas(c)
        if cod:
            g, ks = cod
            L.append(f"- **Pecas:** {g}-{'-'.join(ks)} (" + ', '.join(f'{k} = {gs.get(g, {}).get(k, "?")[:50]}' for k in ks) + ')')
        L += ['', f"**Titulo da Meta:** {c.get('titulo_meta', '')}", '', f"**Na tela:** {c.get('headline_tela', '')}", '',
              f"**Gancho:** {c.get('gancho', '')}", '', "**Corpo:**", str(c.get('corpo', '')), '', f"**CTA:** {c.get('cta', '')}", '']
        if a: L += ['Avisos do conferente:'] + [f'- {x}' for x in a] + ['']
    if la: L += ['## Avisos do lote', ''] + [f'- {x}' for x in la] + ['']
    if gs:
        L += ['## Pecas', '']
        for g, d in gs.items():
            L += [f'- **{g}-{k}:** {v}' for k, v in d.items()]
        L.append('')
    L += ['---', f"Placar: 🟢 {placar['🟢']}  🟡 {placar['🟡']}  🔴 {placar['🔴']}"]
    txt = '\n'.join(L) + '\n'
    if saida:
        open(saida, 'w', encoding='utf-8').write(txt); print('ficha gravada em', saida)
    else:
        print(txt)
    return 0

def carregar(caminho):
    try:
        lote = json.load(open(caminho, encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f'nao consegui ler {caminho}: {e}')
    cs = lote.get('criativos', []) if isinstance(lote, dict) else None
    if not isinstance(lote, dict) or not isinstance(cs, list) or not all(isinstance(c, dict) for c in cs):
        sys.exit('lote.json precisa ser um objeto com "criativos" em lista de objetos')
    return lote

def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__); return 0
    if a[0] == 'modelo':
        print(json.dumps(MODELO, ensure_ascii=False, indent=2)); return 0
    if len(a) < 2: sys.exit(__doc__)
    lote = carregar(a[1])
    if a[0] == 'checar': return cmd_checar(lote)
    if a[0] == 'combinar':
        try:
            n = int(a[a.index('--max') + 1]) if '--max' in a else 20
        except (IndexError, ValueError):
            sys.exit('--max precisa de um numero')
        return cmd_combinar(lote, n)
    if a[0] == 'ficha':
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            ruim = cmd_checar(lote)
        if ruim and '--forcar' not in a:
            sys.exit('o lote tem criativo BARRADO. Rode "lote.py checar" e corrija antes da ficha (ou --forcar pra rascunho)')
        args = [x for x in a[2:] if x != '--forcar']
        return cmd_ficha(lote, args[0] if args else None)
    sys.exit(__doc__)

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
