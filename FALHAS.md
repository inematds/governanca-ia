# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-22 | os 3 vídeos dos níveis pararam na cota do HeyGen (21/12 01:00) e a retomada automática, ao religar 23 produções, não incluiu este lote; ficou 1 dia parado | depois de uma parada por cota, conferir se o lote está na lista do `CONTINUAR.resultado` da retomada; fora dela, religar o `rodar.sh` e registrar os vigias de novo | infra |
| 2026-12-22 | a ficha do Enterprise dizia "é a lei de lá que vale, não a daqui" (errado: a LGPD pode continuar valendo) e passou nos portões da chamada; corrigida antes de gravar | frase de lei no pedido: "também pode valer", nunca excluir a lei daqui | prompt |
| 2026-12-20 | `novo-guia.py --idiomas` traduziu os `<pre class="saida">` (saídas reais do kit) e a matriz; EN/ES mostravam como "saída real" um texto que o kit não imprime (conferência EN e ES reprovaram com 7) | depois da tradução, repor nos corpos EN/ES as saídas reais (PT, com aviso "o kit imprime em português"; `--lingua` onde o comando tem) e `--guarda` | prompt |
| 2026-12-20 | subagente do guia parou às 15:31 sem processo ativo (só o PT montado); 75 min sem avanço | parar o subagente e terminar na sessão (`--idiomas`, PLAYBOOK, traduções) | infra |
| 2026-12-20 | `risco "pesquisar notícias públicas"` dava R4 (a palavra "públicas" casava com "public") | padrão R4 só com `publi(car\|que\|cacao\|sh)` | prompt |
