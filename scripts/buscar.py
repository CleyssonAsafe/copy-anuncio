#!/usr/bin/env python3
"""Busca nas bibliotecas de copy sem precisar ler os arquivos inteiros.

uso:
  buscar.py <biblioteca> [termos ...] [--cat CATEGORIA] [--nivel NIVEL] [--num N] [--lista] [--completo]

bibliotecas:
  angulos     78 angulos (Problema, Solucao, Produto, Oferta, Genericos)
  ganchos     146 ganchos por categoria e nivel de consciencia
  headlines   80 frameworks de headline
  formatos    114 formatos virais com o reel de referencia (a planilha pula o 37)
  canva       17 formatos com modelo no Canva
  provas      34 provas por parte do anuncio
  objecoes    24 objecoes com como quebrar
  mecanismos  10 tipos de mecanismo
  roteiros    99 roteiros prontos (original, modelo com lacunas, exemplo). --cat promessa|problema|segredo|oferta|historia
  lacunas     as 62 lacunas que os roteiros usam, com explicacao e exemplo
  trilhas     trilhas sonoras por clima

exemplos:
  buscar.py angulos --cat solucao --lista
  buscar.py ganchos --nivel "consciente do produto"
  buscar.py roteiros --cat promessa --num 13 --completo
  buscar.py objecoes tempo
"""
import os, re, sys, unicodedata

REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'referencias')

def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', s.lower()).strip()

def limpa(s):
    return re.sub(r'\*\*|\\', '', s).strip()

def ler(nome):
    with open(os.path.join(REF, nome), encoding='utf-8') as f:
        return f.read().split('\n')

def por_tabela(arquivo):
    """linhas de tabela | N | ... | sob o ultimo '## ' visto"""
    ent, cat, cols = [], '', []
    for ln in ler(arquivo):
        if ln.startswith('## '):
            cat = limpa(ln[3:])
        elif ln.startswith('| #') or ln.startswith('| No |'):
            cols = [c.strip() for c in ln.strip('|').split('|')]
        elif re.match(r'^\| *\d+ *\|', ln):
            cel = [c.strip() for c in ln.strip().strip('|').split('|')]
            titulo = cel[1] if len(cel) > 1 else ''
            corpo = ' | '.join(f'{cols[i]}: {c}' for i, c in enumerate(cel[2:], 2) if c and c != '\u2014' and i < len(cols))
            ent.append({'num': cel[0], 'cat': cat, 'titulo': titulo, 'corpo': corpo})
    return ent

def por_titulo(arquivo, padrao, cat_padrao=r'^## (.+)', cat_fixa=None):
    """blocos que comecam numa linha que casa com padrao (grupos: num, titulo)"""
    ent, cat, atual = [], cat_fixa or '', None
    for ln in ler(arquivo):
        m = re.match(padrao, ln)
        if m:
            atual = {'num': m.group(1), 'cat': cat, 'titulo': limpa(m.group(2)), 'linhas': []}
            ent.append(atual)
            continue
        if cat_fixa is None and cat_padrao:
            c = re.match(cat_padrao, ln)
            if c and not re.match(padrao, ln):
                cat = limpa(c.group(1)); atual = None
                continue
        if atual is not None:
            atual['linhas'].append(ln)
    for e in ent:
        e['corpo'] = '\n'.join(e.pop('linhas')).strip()
    return ent

def carregar(bib, cat_pedida):
    if bib in ('ganchos', 'headlines', 'formatos'):
        ent = por_tabela(f'biblioteca_{"formatos_virais" if bib == "formatos" else bib}.md')
        for e in ent:
            e['cat'] = e['cat'] or 'formato'
            if '1RBRWnibs6' in e['corpo']:
                e['corpo'] += ' | explicacao e imagem locais em referencias/formatos_virais_explicados.md e imagens_formatos/'
        return ent
    if bib in ('angulos', 'provas', 'objecoes'):
        return por_titulo(f'biblioteca_{bib}.md', r'^### (\d+)\. (.+)')
    if bib == 'mecanismos':
        return por_titulo('mecanismos_10_tipos.md', r'^## \*\*TIPO (\d+) · (.+?)\*\*', cat_padrao=None, cat_fixa='mecanismo')
    if bib == 'canva':
        return por_titulo('formatos_organicos_modelos_canva.md', r'^\*\*(\d+)\\?\) (.+?)\*\*', cat_padrao=None, cat_fixa='canva')
    if bib == 'lacunas':
        ent = por_titulo('metodo_preguicoso/lacunas.md', r'^\*\*Lacuna: (\[[^\]]+\])\s*\*\*(.*)', cat_padrao=None, cat_fixa='lacuna')
        for e in ent:
            e['titulo'] = e['num'] + e['titulo']; e['num'] = ''
        return ent
    if bib == 'trilhas':
        ent = por_titulo('trilhas_sonoras.md', r'^\*\*()([^\[*][^*]+)\*\*\s*$', cat_padrao=None, cat_fixa='trilha')[1:]
        corpo, sep, regra = ent[-1]['corpo'].partition('## Cuidado antes de usar')
        if sep:
            ent[-1]['corpo'] = corpo.replace('---', '').strip()
            for e in ent:
                e['corpo'] += '\n\nCuidado: musica com direito autoral so como referencia de clima, no anuncio vai faixa licenciada.'
        return ent
    if bib == 'roteiros':
        ent = []
        pasta = os.path.join(REF, 'metodo_preguicoso')
        for f in sorted(os.listdir(pasta)):
            if f.startswith('roteiros_'):
                tipo = f[len('roteiros_'):-3]
                ent += por_titulo(f'metodo_preguicoso/{f}', r'^# Anúncio (\d+) - (.+)', cat_padrao=None, cat_fixa=tipo)
        return ent
    sys.exit(f'biblioteca desconhecida: {bib}\n' + __doc__)

def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__); return
    bib, termos, op = argv[0], [], {}
    i = 1
    while i < len(argv):
        a = argv[i]
        if a in ('--cat', '--nivel', '--num'):
            if i + 1 >= len(argv):
                sys.exit(f'{a} precisa de um valor')
            op[a[2:]] = argv[i + 1]; i += 2; continue
        if a in ('--lista', '--completo'):
            op[a[2:]] = True; i += 1; continue
        termos.append(a); i += 1
    ent = carregar(bib, op.get('cat'))
    if op.get('cat'):
        ent = [e for e in ent if norm(op['cat']) in norm(e['cat'])]
    if op.get('nivel'):
        ent = [e for e in ent if norm(op['nivel']) in norm(e['corpo'])]
    if op.get('num'):
        ent = [e for e in ent if e['num'].lstrip('0') == op['num'].lstrip('0')]
    for t in termos:
        ent = [e for e in ent if norm(t) in norm(e['titulo'] + ' ' + e['corpo'])]
    if not ent:
        print('nada encontrado'); return
    if bib == 'roteiros' and op.get('completo') and not op.get('cat') and len(ent) > 1:
        print('o numero repete entre as categorias. Repita com --cat (promessa, problema, segredo, oferta, historia):')
        op['completo'] = False; op['lista'] = True
    for e in ent:
        cab = f"[{e['cat']}] {e['num'] + '. ' if e['num'] else ''}{e['titulo']}"
        if op.get('lista'):
            print(cab); continue
        corpo = e['corpo'] if op.get('completo') else (e['corpo'][:320] + ('...' if len(e['corpo']) > 320 else ''))
        print(cab + ('\n' + corpo if corpo else '') + '\n')
    print(f'({len(ent)} resultado{"s" if len(ent) != 1 else ""})')

if __name__ == '__main__':
    main(sys.argv[1:])
