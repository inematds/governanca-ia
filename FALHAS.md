# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-20 | `novo-guia.py --idiomas` traduziu os `<pre class="saida">` (saídas reais do kit) e a matriz; EN/ES mostravam como "saída real" um texto que o kit não imprime (conferência EN e ES reprovaram com 7) | depois da tradução, repor nos corpos EN/ES as saídas reais (PT, com aviso "o kit imprime em português"; `--lingua` onde o comando tem) e `--guarda` | prompt |
| 2026-12-20 | subagente do guia parou às 15:31 sem processo ativo (só o PT montado); 75 min sem avanço | parar o subagente e terminar na sessão (`--idiomas`, PLAYBOOK, traduções) | infra |
| 2026-12-20 | `risco "pesquisar notícias públicas"` dava R4 (a palavra "públicas" casava com "public") | padrão R4 só com `publi(car\|que\|cacao\|sh)` | prompt |
