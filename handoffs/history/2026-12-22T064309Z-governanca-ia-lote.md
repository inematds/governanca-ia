# Handoff — 2026-12-22 — lote dos 3 níveis religado, vigias registrados

## Projeto e escopo
governanca-ia, raiz ~/projetos/governanca-ia. O Nei confirmou que "visões" = os 3 níveis e autorizou ("pode fazer") corrigir as fichas, religar os envios e registrar os vigias. Os três passos foram feitos.

## Objetivo atual
Um vídeo 16:9 por nível: Básico (lives1), Avançado (lives7), Enterprise global (lives1). Pronto = os 3 na fila do x3 e, com link, ligados ao guia, README, portal e tópico 989.

## Estado aceito
- [confirmed] Fichas Enterprise e Avançado corrigidas, 1 bloco cada, plano ok, chamada ok, crítico sem engano — arquivo: ~/projetos/output/ev-governanca-niveis/SESSAO.md
- [confirmed] Serviço religado às 03:41; Básico enviado ao HeyGen às 03:42 — arquivo: ~/projetos/output/ev-governanca-niveis/A-avatar.out
- [confirmed] Vigias basico/avancado/enterprise esperando, teto 120 h; l1/l7/l1s com teto de 168 h — arquivo: ~/projetos/wifi/continua/estado.json
- [confirmed] Lote original: itens x3 5205, 5210 e 5214 na fila; 5217 publicado e ligado — commit a71df3b

## Proposto / tentado, não confirmado
- [unverified] Avançado e Enterprise: o serviço envia um depois do outro, após baixar o anterior; ainda não enviados quando este texto foi gravado

## Decisões
- "Visões" = os 3 níveis (Nei, 22/12)
- Enterprise: "a lei de lá também pode valer, além da daqui"; Avançado: "a versão que piorou é reprovada"

## Não fazer (restrições e travas)
- Não editar rodar.sh nem as fichas enquanto o serviço ev-governanca-niveis roda — fonte: ~/projetos/output/ev-governanca-niveis/rodar.sh
- Não reenviar avatar que já tenha id — fonte: ~/projetos/explicavideos/bot/avatar.sh
- Não publicar vídeo à mão: vai pela fila do x3 — fonte: handoffs/history/2026-12-21T035402Z-governanca-ia-lote.md
- Criar no HeyGen só pelo estúdio; nunca trocar de plano; nada de API ou modelo local novo sem autorização; não mexer no Vercel; não apagar no Telegram — fonte: ~/.claude/CLAUDE.md
- Não usar nomes internos do PDF — fonte: tests/test_kit.py
- Não fazer parecer jurídico nem prometer conformidade ou retorno; a Atlas é fictícia — fonte: handoffs/history/2026-12-20T210649Z-governanca-ia-lote.md
- Não acrescentar lei, data ou número fora do mapa — fonte: kit/dados/jurisdicoes.json

## Arquivos alterados
- `FALHAS.md` — duas linhas de 22/12
- Fora do projeto: ~/projetos/explicavideos/textos/EV-governanca-{enterprise,avancado} (originais em antes-20261222), ~/projetos/output/ev-governanca-niveis/{pedidos.sh,SESSAO.md}, ~/projetos/wifi/pendencias.md

## Memória e regras duráveis tocadas
- ~/.claude/projects/-home-nmaldaner-projetos-governanca-ia/memory/project_governanca_ia.md — leitura das "visões" confirmada

## Verificação
- Rodado: `python3 -m unittest discover -s tests -t .` → 31 testes, OK
- Rodado: checar_material, checar_chamada e critico_chamada nas 2 fichas → aprovadas (notas 7 e 8)
- Não rodado: visual, render e QA — o serviço faz depois dos avatares

## Estado em execução
- Processos em segundo plano: serviço systemd ev-governanca-niveis; parar com `systemctl --user stop ev-governanca-niveis`
- Servidores / portas: nenhum
- Worktrees / branches abertos: nenhum

## Perguntas abertas e adiados
- Adiado: manchete da ficha A do lote original, revisor do PLAYBOOK, `novo-guia` que traduz pre.saida

## Pela metade
- Os 3 vídeos — parou em: fase avatar, com o serviço rodando — falta: visual, entrega e embeds

## Próxima ação exata
Nenhuma obrigatória: serviço, fila x3 e vigias seguem sozinhos. Se vier FALHOU no v3, ler ~/projetos/output/ev-governanca-niveis/rodar.log e religar a peça só se ela não tiver id. Não precisa de aprovação nova.

## Mapa de retomada
- `~/projetos/output/ev-governanca-niveis/SESSAO.md` — estado do lote
- `~/projetos/output/ev-governanca-niveis/rodar.log` — andamento
- `FALHAS.md` — o que já quebrou

## Perguntas-teste
1. Qual é a tarefa atual e o critério de pronto? → 3 vídeos, um por nível, na fila x3 e ligados ao guia — fonte: ~/projetos/output/ev-governanca-niveis/SESSAO.md — chave: `nível` | `níveis`
2. Qual foi a última decisão e por quê? → tirar "não a daqui", porque a LGPD pode continuar valendo — fonte: FALHAS.md — chave: `LGPD`
3. O que não pode mudar? → não reenviar avatar que já tem id — fonte: ~/projetos/explicavideos/bot/avatar.sh — chave: `id`
4. O que está pela metade? → a produção dos 3 vídeos no serviço — fonte: ~/projetos/output/ev-governanca-niveis/rodar.log — chave: `ev-governanca-niveis`
5. Qual é a próxima ação, por quê, e precisa de aprovação? → nenhuma, só acompanhar — fonte: ~/projetos/output/ev-governanca-niveis/SESSAO.md — chave: `acompanhar` | `nenhuma`

## Checagem de compartilhamento
- Sem segredos, tokens, cookies, dados pessoais ou endpoints privados: sim


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: 5b90e78457d57c75b1a4b7899876a74f59abe0ec · branch: main
- arquivos sujos fora de handoffs/: 0
- `FALHAS.md` · sha256:a255dbeac247 · citado
<!-- handoff-estado:fim -->
