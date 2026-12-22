# Handoff — 2026-12-22 — conferência dos lotes de vídeo; religar os 3 vídeos dos níveis

## Projeto e escopo
governanca-ia, raiz ~/projetos/governanca-ia. O Nei confirmou (22/12) que "visões" = os 3 níveis e, depois da conferência, respondeu "pode fazer" aos 3 passos listados em Próxima ação. Produção dos vídeos em ~/projetos/explicavideos/textos/EV-governanca-{basico,avancado,enterprise} e ~/projetos/output/ev-governanca-niveis.

## Objetivo atual
Um vídeo 16:9 por nível: Básico (lives1), Avançado (lives7), Enterprise global (lives1). Pronto = os 3 na fila do x3 e, com link, ligados ao guia, README, portal e tópico 989.

## Estado aceito
- [confirmed] Lote original terminou — evidência: arquivo: ~/projetos/output/ev-governanca-ia/ESTADO (FEITO). Itens x3 5205, 5210 e 5214 ainda na fila; 5217 publicado (5Aln8R7CsEA) e ligado — evidência: commit a71df3b
- [confirmed] Lote dos níveis parou em 21/12 01:00 por cota diária do HeyGen, só com as fichas prontas — evidência: arquivo: ~/projetos/output/ev-governanca-niveis/rodar.log
- [confirmed] Cota liberada em 21/12 07:05; a retomada automática não incluiu estes 3 — evidência: arquivo: ~/projetos/output/heygen-cota-20261220-2139/CONTINUAR.resultado

## Proposto / tentado, não confirmado
- [unverified] Correções das fichas, religada e vigias: autorizadas, ainda não feitas no momento deste handoff

## Decisões
- "Visões" = os 3 níveis (Nei, 22/12)
- Enterprise: "a lei de lá também pode valer, além da daqui"; manchete "SEU AGENTE ATENDE OUTRO PAÍS? A LEI DE LÁ PODE VALER". Motivo: "não a daqui" está errado, a LGPD pode continuar valendo
- Avançado: suavizar "a versão que piorou não sobe", porque o kit só responde "não promove"

## Não fazer (restrições e travas)
- Criar no HeyGen só pelo estúdio (assinatura); API só para status e download; nunca trocar de plano — fonte: ~/.claude/CLAUDE.md
- Não publicar vídeo à mão: vai pela fila do x3 — fonte: handoffs/history/2026-12-21T035402Z-governanca-ia-lote.md
- Não reenviar avatar que já tenha id ou envio ambíguo — fonte: ~/projetos/explicavideos/bot/avatar.sh
- Não usar nomes internos do PDF em nada público — fonte: tests/test_kit.py
- Não fazer parecer jurídico nem prometer conformidade ou retorno; a Atlas é fictícia — fonte: handoffs/history/2026-12-20T210649Z-governanca-ia-lote.md
- Não acrescentar lei, data ou número fora do mapa — fonte: kit/dados/jurisdicoes.json
- Não mexer no Vercel; não apagar nada no Telegram; nada de modelo local novo nem API sem autorização — fonte: ~/.claude/CLAUDE.md
- Não mexer nas mudanças de outras sessões no repo explicavideos — fonte: git status daquele repo em 22/12

## Arquivos alterados
- nenhum até este handoff

## Memória e regras duráveis tocadas
- nenhuma

## Verificação
- Rodado: `python3 -m unittest discover -s tests -t .` → Ran 31 tests, OK
- Rodado: busca dos termos internos nas 3 fichas → só no pedido-original.txt, na lista de proibições
- Não rodado: avatar, visual, render e QA dos 3 vídeos — parados pela cota

## Estado em execução
- Processos em segundo plano: nenhum desta sessão
- Servidores / portas: nenhum
- Worktrees / branches abertos: nenhum

## Perguntas abertas e adiados
- Adiado: manchete da ficha A do lote original, revisor do PLAYBOOK, `novo-guia` que traduz pre.saida

## Pela metade
- Vídeos dos níveis — parou em: fase avatar — falta: corrigir fichas, prepare, avatar, visual, entrega
- Vigias governanca-embed-basico/avancado/enterprise — parou em: estado falhou — falta: registrar de novo

## Próxima ação exata
Já autorizada pelo Nei ("pode fazer", 22/12): (1) corrigir as fichas Enterprise e Avançado; (2) religar os 3 envios no estúdio HeyGen; (3) registrar de novo os 3 vigias dos níveis e renovar o prazo dos 3 antigos (l1, l7, l1s), que vence em 22/12 às 17:05.

## Mapa de retomada
- `handoffs/history/2026-12-20T210649Z-governanca-ia-lote.md` — contexto do projeto
- `~/projetos/output/ev-governanca-niveis/rodar.sh` — fases do lote
- `~/projetos/explicavideos/bot/avatar.sh` — regras de reenvio

## Perguntas-teste
1. Qual é a tarefa atual e o critério de pronto? → 3 vídeos, um por nível, na fila do x3 e ligados ao guia — fonte: ~/projetos/output/ev-governanca-niveis/SESSAO.md — chave: `ev-governanca-niveis` | `nível`
2. Qual foi a última decisão e por quê? → visões = 3 níveis; corrigir a frase legal do Enterprise — fonte: só nesta conversa — chave: `níveis`
3. O que não pode mudar? → criar no HeyGen só pelo estúdio — fonte: ~/.claude/CLAUDE.md — chave: `estúdio`
4. O que está pela metade? → a fase avatar dos 3 vídeos — fonte: ~/projetos/output/ev-governanca-niveis/ESTADO — chave: `avatar`
5. Qual é a próxima ação, por quê, e precisa de aprovação? → corrigir fichas e religar; já autorizada — fonte: só nesta conversa — chave: `religar`

## Checagem de compartilhamento
- Sem segredos, tokens, cookies, dados pessoais ou endpoints privados: sim


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: a71df3ba8095b524ae365972c95a1adefbe4c539 · branch: main
- arquivos sujos fora de handoffs/: 0
- `handoffs/history/2026-12-20T210649Z-governanca-ia-lote.md` · sha256:bedfb650f6d3 · citado
<!-- handoff-estado:fim -->
