---
name: copy-anuncio
description: Cria copy e lote de anuncios (roteiro de video, titulo da Meta, headline de tela, gancho, corpo e CTA) pelo metodo do @renanmsap com as regras da casa do Cleysson por cima. Use em qualquer pedido de anuncio, criativo, roteiro de anuncio, lote de criativos, gancho, headline ou titulo de campanha, de cliente ou da agencia. Traz 78 angulos, 146 ganchos, 80 headlines, 114 formatos virais, 34 provas, 24 objecoes, 10 mecanismos e 99 roteiros prontos, um buscador pra nao ler tudo e um conferente que barra titulo com renda, prazo, promessa, "mentoria", nome do produto ou sem o publico, oferta em servico com conversa, atributo pessoal, idade e sexo no lead de WhatsApp, e copy com "zap", "tu" ou travessao.
---

> Dados da SUA agencia (clientes, servidor, planilhas): se existir `~/.claude/fichas-clientes/notas/copy-anuncio.md`, ler antes. Fica fora do repositorio publico.


# copy-anuncio

Processo pra criar anuncio que vende, montado com o curso Biblioteca de Angulos do @renanmsap (6 aulas e as bibliotecas) que o Cleysson mandou em 17/10/2026. **As regras da casa ganham do curso sempre.** Onde os dois batem, esta escrito aqui o que vale.

`SK` = `~/.claude/skills/copy-anuncio`. Material em `SK/referencias/`. Nao ler biblioteca inteira, usar o buscador:

```bash
python3 -I ~/.claude/skills/copy-anuncio/scripts/buscar.py angulos --cat produto --lista
python3 -I ~/.claude/skills/copy-anuncio/scripts/lote.py checar <pasta do cliente>/lote.json
```

Tudo que e do cliente (briefing preenchido, lote.json, entrega) fica na pasta do cliente, nunca dentro da skill.

## 0. Antes de escrever uma linha

1. **Destino do anuncio.** Decide nivel de consciencia e se oferta entra.
   - `whatsapp` com Advantage+: consciencia ALTA. Niveis permitidos: **consciente do produto e totalmente consciente**. Consciente da solucao e angulo de Problema puro so com o ok do Cleysson. O servico aparece no TITULO, no primeiro segundo (gancho ou headline de tela) e na mensagem pronta do CTA. Nada de peca educativa nem leva dividida em topo e meio. **Idade e sexo nao entram na copy.**
   - `whatsapp`, `formulario`, `site` ou `vsl` que levam pra conversa: **sem preco, vaga, bonus, desconto, gratis nem garantia**. Vende o RESULTADO e convida pra conversa. Oferta, ancoragem e garantia ficam na reuniao.
   - `vsl`: o anuncio vende o VIDEO e nao revela tudo que o video conta.
   - `venda_direta` de produto barato: oferta pode entrar se for REAL. Pagina de venda em `referencias/modelo_pagina_vendas_low_ticket.md`.
2. **Material do cliente primeiro.** Kit, docs, anuncios que ja rodam. O que existe la nao se inventa por cima. Campanha com varios videos do cliente: transcrever so uns 3 (primeiro, meio e ultimo), os outros usam o tom desses 3 e o nome do arquivo. Cada peca leva o semaforo: 🟢 corpo igual ao material, 🟡 do material mas mexido (dizer qual regra obrigou), 🔴 invencao minha (dizer de onde saiu, precisa do aval dele).
3. **Voz da marca.** Ler as legendas do Instagram do cliente e montar o guia de voz: vocabulario, bordoes, emojis, tamanho de frase, como chama o publico. Escrever igual. O `~/scripts-temporarios/ig-hashtag/perfil.py` lista os reels (`N=30 python3 -I perfil.py <usuario>`), mas corta a legenda em 90 caracteres: pro guia, ler a legenda inteira.
4. **Nicho restrito** (poker, apostas, cripto, emagrecimento): nada do nicho nem da giria dele em titulo, texto, tela e nomes na Meta. A giria entra no `nicho_restrito` do lote.json (no poker: leak, variancia, mesa, limite, ABI, stack, torneio, jogar, jogador). O audio pode falar, avisar o risco.
5. **Nicho regulado.** Academia, estetica, harmonizacao, odontologia, nutricao, fisioterapia, psicologia e medicina contam como **saude** (no lote.json `nicho` pode ser `saude` ou o nome do nicho, o conferente entende):
   - "ajudo a", "trabalha para", nunca "cura", "resolve", "acabe com", "diga adeus", "rejuvenesce X anos", "perca X kg", "tratar na raiz", "voce vai", nem prazo ou numero de sessoes em nenhuma parte da peca.
   - Nunca falar da aparencia de quem ve (rugas, olheiras, papada, bigode chines, rosto cansado, flacidez). Em estetica o titulo segmenta pelo procedimento ou pela decisao, nao pela aparencia.
   - **Antes e depois e proibido.** Ficam fora a prova 12, o roteiro promessa 35 e o gancho 60.
   - Depoimento com resultado leva "os resultados podem variar".
   - Profissional de saude (menos academia): nome completo e registro, declarados em `profissional` no lote.json, e o registro aparece na peca (tela, corpo ou CTA).
   - Nome de remedio com receita nunca (Botox, toxina botulinica, Dysport, Xeomin, Ozempic, Mounjaro): o Google proibe ate na pagina e a Meta restringe.
   - **Google** (`"plataforma": "google"`): sem emoji, sem caixa alta, sem pontuacao repetida, sem telefone no texto, sem remarketing nem publico semelhante em saude.
   **Protecao veicular:** sem afirmar cobertura, sem carro reserva, sem "a gente resolve", situacao do dia a dia e nao medo, e o disclaimer "Coberturas, carencias, limites e condicoes conforme o regulamento da associacao. Consulte antes de contratar." Financeiro e juridico: auditar ate a headline do kit.
6. **Nunca afirmar atributo pessoal de quem ve** (peso, corpo, doenca, idade): politica da Meta, em qualquer nicho.
7. **Anuncio da propria agencia:** empresario de porte (industria, fabrica, academia, padaria e farmacia grandes), gente bem vestida, ambiente limpo. No roteiro e na imagem, nada de cigarro, bebida, bar, boteco, regata ou gesto vulgar. Video com foto real tratada e motion por cima, nunca personagem desenhado nem slide de fotos.

## 1. Briefing

- Copiar `referencias/briefing_de_copy.md` pra pasta do cliente e preencher la (publico, anti-ICP, desejos, o que ja tentou, frustracoes, objecoes, promessa, mecanismo do problema e da solucao, credibilidade). Responder tambem as lacunas que os roteiros usam (`buscar.py lacunas --lista`).
- **Dor de verdade, com a frase exata do publico:** comentarios de video do YouTube do nicho, avaliacoes negativas no Google dos concorrentes pra negocio local, Reclame Aqui do concorrente.
- Faltou argumento na hora de escrever = briefing incompleto. Voltar e completar, ou perguntar ao Cleysson.

## 2. Nivel de consciencia e angulo

| Nivel | A pessoa | O anuncio precisa | Categoria de angulo e gancho |
|---|---|---|---|
| Inconsciente | nao sabe que tem o problema | despertar o problema | Problema |
| Consciente do problema | sente, nao conhece solucao | mostrar que existe solucao | Problema, Solucao |
| Consciente da solucao | conhece solucoes, nao a sua | mostrar o seu mecanismo | Solucao, Produto |
| Consciente do produto | conhece voce, nao comprou | provar e quebrar objecao | Produto, Oferta |
| Totalmente consciente | falta o empurrao | oferta e chamada direta | Oferta |

Genericos (70 a 78) servem em qualquer nivel. **Totalmente consciente sem oferta liberada** (o caso comum no lead de WhatsApp): Genericos 70 a 78, Produto 49 (objecao respondida) e 50 (anti-venda), e Oferta so 54 (exclusividade real), 66 (justificativa) e 67 (condicao ou qualificacao). Corpo de produto e chamada direta com motivo.
- 1 a 2 angulos por nivel PERMITIDO pelo destino: `buscar.py angulos --cat produto --lista`. Angulo de Oferta em lead de servico so com oferta real liberada.
- Angulo e ponto de vista. Nao e gancho nem formato. O prompt de cada angulo serve pra IDEIA ("me de ideias de anuncio usando o angulo X"), o texto que sai nunca vai pro lote.

## 3. Megazord: escolher as pecas ANTES de escrever

Uma ficha por criativo com: **nivel, angulo, formato, dor, estrutura invisivel, prova, objecao, mecanismo, CTA.**
- **SDSC da casa:** cada criativo tem 1 publico, 1 dor propria, solucao e CTA. A LEVA tem angulos e dores diferentes, nunca variacao da mesma coisa.
- **O corpo muda com o nivel (aula 05), com a dor sempre presente:**
  - de problema: problema com prova e consequencia, solucao com prova e objecao, produto com prova e objecao.
  - de solucao: solucao com prova e objecao, produto com prova e objecao.
  - de produto: so o produto, pode empilhar 3 ou 4 provas.
  - de oferta: so a oferta.
- **Um estimulo por anuncio:** 1 tipo de prova e 1 objecao, de 1 a 3 argumentos (excecao: produto com 3 ou 4 provas). A ordem tambem e variavel.
- **Quando passa pelo problema:** problema, consequencia, SOLUCAO (o mecanismo), produto, CTA. O erro numero 1 e pular do problema pro produto.
- Estrutura invisivel: `referencias/estrutura_invisivel.md` (8 elementos, 14 combinacoes). As combinacoes 1 a 5 fecham com escassez ou urgencia no CTA. Em servico com conversa o CTA vai sem isso, com beneficio e motivo.
- Prova: `buscar.py provas --cat produto`. A demonstrativa e a mais forte. Numero sem fonte vira descredito, nunca inventar.
- Objecao: `buscar.py objecoes --num N`. Os 5 tipos da aula 02 na biblioteca: tempo = 10, dinheiro = 18 e 19, esforco e conhecimento = 9 e 17, risco = 13, 16 e 21. Se a solucao exige mesmo muito tempo, dinheiro ou conhecimento, dizer isso de proposito vira FILTRO: afasta quem nao serve e atrai o cliente certo.
- Mecanismo: `buscar.py mecanismos --lista`. Pra criar um do zero, `referencias/metodo_forja.md`.

## 4. Formato

- Na opiniao do curso e a maior alavanca: o anuncio precisa parecer conteudo e nao propaganda. Hook rate alto com copy media ganha de copy perfeita que ninguem para pra ver.
- `buscar.py formatos caixinha` e `buscar.py canva --lista`. Quando a referencia e o Doc 1RBRW, a explicacao e a imagem ja estao em `referencias/formatos_virais_explicados.md` e `imagens_formatos/`. Nos outros, abrir so o reel do formato escolhido, nunca a lista inteira.
- Cuidados em `referencias/biblioteca_formatos_virais.md`: Choquei e noticia so como estetica com fato VERDADEIRO, sem notificacao falsa de celular, sem saude ou atributo pessoal de quem ve, sem cena de filme com direito autoral, conversa de WhatsApp simulada num WhatsApp real.
- Imagem parada sobe como VIDEO MP4 curto, H.264, no minimo 720x1280 (padrao 1080x1920), medido antes de subir. Assim a Meta mede a taxa de gancho.

## 5. Escrever

1. **Partir de um roteiro que ja rodou:** `buscar.py roteiros --cat promessa --lista`, depois `buscar.py roteiros --cat promessa --num N --completo` (repetir o --cat, o numero repete entre as categorias). Cada um tem o original, o modelo com lacunas e um exemplo. Modelar rende mais do que escrever do nada. Usar a ESTRUTURA, nunca a promessa de renda nem o numero do original.
2. **A IA escreve peca, nunca o anuncio inteiro de uma vez.** Corpo, gancho e CTA saem separados.
3. **Squad de copy:** a escrita passa pelo comando `copy-master` (`~/.claude/commands/copy-master.md`). O Cyrus confirma o nivel. Anuncio fica com Kennedy e Kern, com a psicologia do Cialdini. Video organico fica com Carlton, Rutz e Koe, com Blair Warren. Pelo menos 5 ganchos por ideia pra escolher o melhor.
4. **Ordem de escrita:** corpo primeiro. **Gancho e headline por ULTIMO** (`buscar.py ganchos --nivel "consciente do produto"`, `buscar.py headlines --cat produto`). Gancho e headline da mesma categoria do angulo ou vizinha.
5. **Gancho:** 3 a 5 segundos, segmenta pelo que fala, pelo que esta escrito e pelo que aparece. Direto ("dono de academia") ou indireto ("se voce conhece alguem que..."). Comunicacao concreta ganha da abstrata: "trocar de carro" no lugar de "independencia financeira".
6. **Headline de tela (aula 05):** todo video leva. Contexto + nivel de consciencia. Anuncio de problema nao poe a solucao na headline. Destaque e nao beleza: letra normal em tarja preta, ou amarelo com preto, dentro da area segura, longe do perfil em cima, dos botoes do lado e do Saiba Mais embaixo.
7. **Minimo obrigatorio de todo anuncio:** beneficio nas 3 camadas (funcional, dimensional, emocional), uma objecao quebrada (tempo, dinheiro, esforco, conhecimento, risco) e uma prova ou credibilidade.
8. **Correcoes da aula 05 em todo anuncio:** edicao super dinamica ou nenhuma, nunca o meio-termo. Na solucao, dizer o que NAO resolve e o que resolve. Falou de resultado, mostrar na tela.
9. **CTA:** diz a acao, o que acontece depois do clique e um motivo ou estimulo que muda de um anuncio pro outro ("porque eu vou te ajudar a..."), sem vaga nem urgencia inventada. O produto ja foi desenvolvido antes dele. Lead de WhatsApp fecha mandando tocar no botao e chamar no WhatsApp, com a mensagem pronta citando o servico. Em dialogo o CTA pode ser fala de um personagem. **Nunca "zap", "whats" nem "wpp", e WhatsApp escrito inteiro.** Botao da Meta e "Saiba Mais". Formulario instantaneo usa "Cadastre-se".
10. **Titulo da Meta** (campo title, sem texto principal): curto, UM DIFERENTE por criativo. Cita o publico ou a condicao variando a formula (vocativo, pergunta, possessivo, condicao), no maximo 3 comecando com a mesma palavra, cidade em 4 a 6 de cada 10 titulos salvo regra do cliente. No WhatsApp o servico aparece no titulo, no primeiro segundo e na mensagem do CTA. **Proibido:** renda ou faturamento como resultado, prazo colado a resultado, verbo de promessa ("garanta", "sem risco"), a palavra "mentoria", o nome do produto, do metodo ou da marca. **Permitido:** identidade e prova em 1a pessoa do expert, o mecanismo, a dor dita como fato ("se voce parar de trabalhar, a renda para"), pergunta de identificacao.
11. **Escrita:** voce, seu e sua, nunca tu, teu e tua. Sem travessao em nada, nem na ficha. "Facebook" com F maiusculo, nunca "FB", plural ou verbo. Sem muleta de IA ("nao e so X, e Y", tres adjetivos seguidos, "jornada", "transforme", frase de efeito vazia).
12. **Arte estatica:** faixa no rodape com o botao de CTA, sem telefone. Logo de Facebook, Instagram e WhatsApp so a oficial, pequena, na cor oficial ou branco ou preto. Logo da Meta (o infinito) nunca. Arte nunca identica a anterior. Arte que pede criatividade passa pelo `design-squad` antes de produzir.
13. **Trilha:** escolher o clima com `buscar.py trilhas --lista`. No anuncio vai faixa licenciada parecida, nunca a musica com direito autoral.

## 6. Leva e multiplicacao

- **A leva nova segue a SDSC:** cada criativo com angulo e dor proprios (`"tipo": "leva"`, o padrao). O conferente barra angulo ou dor repetidos.
- **Lote de 20** = dividir igual pelos niveis permitidos. No WhatsApp sao 10 de consciente do produto e 10 de totalmente consciente. Com consciente da solucao liberado, 7, 7 e 6.
- **Multiplicacao por pecas e pra VARIAR O VENCEDOR** (no curso, o vencedor ganha 7 a 10 variacoes) ou quando o Cleysson pedir. Vai num lote com `"tipo": "variacoes"`.
  - Pecas numeradas por angulo como no curso: A de angulo, H de gancho, B de corpo, C de CTA. No lote.json: `"pecas": {"A1": {"H1": "...", "B1": "...", "C1": "..."}}` e no criativo `"pecas": "A1-H2-B1-C1"`.
  - `lote.py combinar lote.json --max 10` combina so dentro de cada angulo e cada variacao muda pelo menos 2 pecas. Com 5 H, 4 B e 3 C saem no maximo 12 assim. A conta de 180 do curso e 60 combinacoes x 3 formatos.
  - Outra multiplicacao do curso: o mesmo anuncio adaptado pra 3 a 5 formatos, mudando abertura, linguagem e dinamica.
- Guardar quais pecas cada criativo usa, pra ler a metrica depois. O NOME do anuncio na Meta segue o padrao da casa, as pecas ficam na ficha.

## 7. Conferir antes de entregar

1. `lote.py modelo > <pasta do cliente>/lote.json`, trocar todo `<preencher>` e rodar `lote.py checar`. Todo BARRADO se corrige. Aviso se resolve ou se explica na entrega.
2. **Critico cetico.** Teste "Yeah, sure": ler cada afirmacao como o lead mais desconfiado e responder "Yeah, sure". Se a frase seguinte nao prova, prova ou corta. Logica A-B do titulo: definir o que a persona faz hoje (A) e o que quer (B). O "mesmo que" nao pode contradizer A. Comparar com a versao anterior e com a promessa dos concorrentes.
3. `lote.py ficha lote.json entrega.md` monta a entrega com a ficha de cada criativo, o semaforo com o motivo, os avisos, a legenda das pecas e o placar. A ficha recusa lote com BARRADO.
4. Mexeu nas regras do conferente: rodar `python3 -I ~/.claude/skills/copy-anuncio/scripts/testes_lote.py`. Ele roda as 3 baterias (126 casos das regras, 120 casos de redator e 50 textos inocentes) e tem que dar tudo certo. As 5 lacunas conhecidas estao marcadas no testes_casos.py.

## 8. Entregar

- **Video narrado:** ROTEIRO aprovado no chat (fala por cena e o que aparece), depois o AUDIO aprovado (mandar o arquivo), so entao o video. Nada de voz nem render antes do sim.
- Pra mandar pro cliente: um bloco de texto copiavel.
- Pergunta com botoes, uma por vez, com `multiSelect: true` quando as opcoes podem se somar (estilo, formato, angulo, produto), regra de 10/12/2026. O que o cartao do Trello ou o funil padrao ja definem nao se pergunta.

## Depois de rodar: metrica diagnostica, nao decide

| Metrica | Ruim aponta pra |
|---|---|
| Hook rate de 3 s, meta 40% ou mais | gancho ou formato |
| Tempo medio de visualizacao | estrutura, ordem, palavra dificil |
| CTR, 0,5% e baixo | angulo, promessa ou CTA |

- **Quem decide pausar ou escalar e o custo por lead QUALIFICADO na janela recente.** Nunca pausar criativo com menos de R$100 gastos (regra HARD de 07/12/2026, ver `ref_criativo_zero`). A partir de R$100 sem lead qualificado pode pausar, e na ABO a verba vai pros ligados. Criativo novo vai em conjunto SEPARADO. Estrutura 1 sem verba dita: cada criativo a R$10 por dia, todos ativos.
- O teste do curso (1 conjunto com 10 anuncios a R$6, matar com 100 cliques) NAO vale aqui.
- Toda semana: o gancho, o angulo, a estrutura e o formato que ganharam viram o briefing do proximo lote.

## Mapa das referencias

| Arquivo | O que e |
|---|---|
| `aula01` a `aula06` | resumo das 6 aulas. A 06 e o processo inteiro, a 02 o minimo obrigatorio, a 05 corpo por nivel, headline, mecanismo, prova e objecao |
| `biblioteca_angulos.md` | 78 angulos com o que faz, exemplo e prompt |
| `biblioteca_ganchos.md` | 146 ganchos com nivel e observacao |
| `biblioteca_headlines.md` | 80 frameworks de headline com o classico e o autor |
| `biblioteca_formatos_virais.md` + `formatos_virais_explicados.md` + `imagens_formatos/` | 114 formatos com reel de referencia, explicacao e 39 imagens |
| `formatos_organicos_modelos_canva.md` | 17 formatos com modelo no Canva do autor |
| `biblioteca_provas.md`, `biblioteca_objecoes.md` | 34 provas e 24 objecoes |
| `mecanismos_10_tipos.md`, `metodo_forja.md` | os 10 tipos de mecanismo e o metodo pra criar um |
| `estrutura_invisivel.md` | 8 elementos e 14 combinacoes |
| `briefing_de_copy.md` | modelo de briefing, copiar pra pasta do cliente |
| `metodo_preguicoso/` | 99 roteiros prontos e as 62 lacunas, indice no `LEIA.md` |
| `trilhas_sonoras.md` | trilhas por clima |
| `modelo_pagina_vendas_low_ticket.md` | pagina de venda direta de produto barato |

Os arquivos originais baixados (planilhas, CSVs, PDFs) ficam em `~/scripts-temporarios/regras-anuncio/`.
