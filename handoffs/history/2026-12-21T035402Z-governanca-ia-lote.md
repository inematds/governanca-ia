# Handoff — governanca-ia (21/12/2026): 3 vídeos novos, um por nível

## Objetivo
O Nei respondeu à pergunta aberta ("3 partes" = só conteúdo ou 3 vídeos?) com: "faca um video para cada uma das visoes" (terminal, 21/12/2026).
Leitura assumida (o recall não trouxe nenhum caso anterior): um vídeo 16:9 por nível. Isso foi dito a ele e fica pendente de confirmação. A outra leitura possível seria Roadmap/Playbook/Kit.

## Feito (não refazer)
- Tudo do handoff 2026-12-20T210649Z (kit, guia PT/EN/ES, portal, Telegram 989, lote ev-governanca-ia).
- Lote ev-governanca-ia: A (lives1) e B (lives7) FEITOS, ou seja, estão na fila do x3. C estava na fase visual às 00:43 de 21/12 e D vem depois.
- Lote novo `~/projetos/output/ev-governanca-niveis` (`rodar.sh` e `pedidos.sh`; o pedidos.sh faz source dos FATOS/KIT/MATERIAL do lote original), com o serviço systemd `ev-governanca-niveis` iniciado às 00:48:
  - A EV-governanca-basico: Básico, lives1
  - B EV-governanca-avancado: Avançado, lives7
  - C EV-governanca-enterprise: Enterprise global, lives1
- Não há Short novo: os 2 canais já recebem Short no lote original (C e D).
- Vigias do continua governanca-embed-basico, -avancado e -enterprise (v3 msgs 5799–5801, teto de 60 h), com o CONTINUAR.md em cada pasta embed-*.
- Registros: SESSAO.md e LINKS.md do lote novo, wifi/pendencias.md (no topo) e memória do projeto.

## Em aberto
1. Confirmar com o Nei a leitura de "visões".
2. Conferir as fichas novas: grep dos termos internos (o padrão base64 está em `tests/test_kit.py`) e a manchete, que não deve prometer bloqueio.
3. Itens 3–5 do handoff anterior, que continuam valendo:
   - manchete da A antiga;
   - revisor do PLAYBOOK;
   - novo-guia sem tradução de pre.saida.

## Não fazer
- Não mexer no rodar.sh do lote ev-governanca-ia enquanto ele roda.
- Não publicar à mão e não relançar o HeyGen.
- Não usar nomes internos do PDF.
- Não fazer parecer jurídico.
- Não mexer no Vercel.
- Não apagar nada no Telegram.


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: 01cd5c7ac57d3d88b5d4503091d72bdd1870b3bd · branch: main
- arquivos sujos fora de handoffs/: 0
- `tests/test_kit.py` · sha256:bf87a5b7595e · citado
<!-- handoff-estado:fim -->
