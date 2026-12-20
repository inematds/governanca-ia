# Handoff — governanca-ia (kit, guia, portal e Telegram publicados; vídeos em andamento)

## Objetivo
Pedido do Nei (terminal, 20/12/2026): "quero um novo projeto inema.consult lives1 lives7 analise nao no nosso sistema mas de uma forma geral como gerenciar sistemas e agentes de forma globalr com visao de governanca, publique no portal e divide em 3 partes basico, avancado e enterplise global" + PDF interno `INEMA_Governanca_e_Autonomia.pdf` (cópia em ~/projetos/output/ev-governanca-ia/conteudo/).

## Feito (não refazer)
- Repo público inematds/governanca-ia (main, último commit do código 2c117b5; handoff 7fc26f3). Kit `python3 -m kit` com regua, risco, matriz, politica, evals, evidencias, valor, isolamento, maturidade e jurisdicao. 31 testes (`python3 -m unittest discover -s tests -t .`). Também: docs/01-basico, 02-avancado, 03-enterprise-global; exemplos/atlas (empresa fictícia); PLAYBOOK PT/EN/ES (passos 1–12 rodados do zero no scratchpad, menos o timer systemd do passo 12); FALHAS.md.
- Guia https://inematds.github.io/governanca-ia/guia/ (+ en/, es/), 200 nas 3; `pronto-para-revisar.py governanca-ia` PRONTO. Corpos em ~/projetos/output/governanca-ia-guia/corpo.{pt,en,es}.html (montar com `novo-guia.py governanca-ia --guarda`).
- Revisor independente: PT aprovado 8 (2 termos corrigidos); EN 7 → conferência 8; ES 7 → conferência 9 (tradução tinha traduzido as saídas reais do kit; restauradas em PT com aviso).
- Portal: portal 15f8050 · inemabuscas 7d278b9 · inemapro 797adb4 (card 🛡️ governanca-ia, projectUpdatesData, enrichment `projeto:governanca-ia-guia`).
- Telegram INEMA.CONSULT tópico 989 https://t.me/c/3371114549/989 · MENU msg 1003 · INEMA.VIP 306 msg 35876.
- Lote de vídeo: serviço systemd `ev-governanca-ia` (~/projetos/output/ev-governanca-ia/rodar.sh + pedidos.sh): A EV-governanca-l1 lives1 16:9, B EV-governanca-l7 lives7 16:9, C EV-governanca-l1s lives1 Short, D EV-governanca-l7s lives7 Short; X3_FILA=1. Telas reais em media/01..15.
- Vigias continua `governanca-embed-l1/l7/l1s/l7s` (v3 msgs 5642–5645, teto 48 h): quando o vídeo tiver URL, ligam ao guia, README, portal e tópico 989.
- Registros: ~/projetos/output/ev-governanca-ia/SESSAO.md e LINKS.md; wifi/pendencias.md (topo); wifi/FALHAS.md (novo-guia --idiomas traduz pre.saida); revisor-nota e revisor-falhas.

## Em aberto
1. Vídeos: o avatar A foi enviado ao HeyGen às 15:49 (esperando download); B, C e D vêm depois, pelo próprio rodar.sh. Conferir com `tail ~/projetos/output/ev-governanca-ia/rodar.log` e `cat ~/projetos/output/ev-governanca-ia/ESTADO`.
2. Pergunta ao Nei sem resposta: "3 partes" = só conteúdo (assumido) ou 3 vídeos, um por nível?
3. Manchete da ficha A: "SUA IA NUNCA MAIS PAGA SEM SUA AUTORIZAÇÃO". O kit classifica e confere, não bloqueia sozinho, então a manchete promete um pouco além do que ele faz. Já foi para render; avisado ao Nei.
4. Revisor independente do PLAYBOOK (persona "construir do zero") não foi rodado.
5. Propor no `~/.claude/skills/projetos-landing-guia/assets/novo-guia.py` não traduzir `<pre class="saida">`.

## Não fazer
- Não citar nada dos nomes internos do PDF (o teste SemFonte barra no repo; vale também para vídeo, portal e Telegram).
- Não prometer conformidade legal nem retorno; o mapa de leis não é parecer jurídico. A Atlas é fictícia.
- Não acrescentar lei, data ou número que não esteja em kit/dados/jurisdicoes.json (consultado 20/12/2026).
- Não mexer no Vercel. Nunca apagar no Telegram. Nada de modelo local nem API sem autorização.
- Não publicar vídeo à mão nem relançar HeyGen: o serviço e os vigias cuidam.

## Perguntas-teste
1. Qual é o serviço que produz os vídeos e onde está o log? → `ev-governanca-ia`, ~/projetos/output/ev-governanca-ia/rodar.log
2. Quais canais e formatos? → lives1 e lives7, cada um com 16:9 + Short 9:16
3. Por que EN/ES foram reprovados na 1ª conferência? → saídas do kit traduzidas e apresentadas como reais
4. Onde ficam os corpos do guia para editar? → ~/projetos/output/governanca-ia-guia/corpo.*.html, montar com novo-guia.py --guarda
5. Qual pergunta ao Nei segue aberta? → "3 partes" = só conteúdo ou 3 vídeos por nível


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: f2842e4913bf8828941004fe16dce7727f6df42d · branch: main
- arquivos sujos fora de handoffs/: 0
<!-- handoff-estado:fim -->
