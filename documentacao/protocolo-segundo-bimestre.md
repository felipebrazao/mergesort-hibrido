# Protocolo experimental — segundo bimestre

Registrado em 26/11/2026, antes da coleta final. Entrega prevista: 27/11/2026.

## Pergunta e comparação

Investigar como o limiar k afeta o tempo e as operações do Merge Sort com Insertion Sort. PURO usa caso-base de tamanho 1. H1 repete esse caso-base como controle de equivalência; H4, H8, H16, H24, H32, H48 e H64 variam exclusivamente o corte. Todas as variantes usam intercalação binária estável, buffer pré-alocado, sem detectar runs ou dispensar intercalações.

## Instâncias

- Tamanhos: 1024, 4096, 16384, 65536, 262144 e 1048576.
- Extensão registrada em 26/11/2026, antes de sua medição: incluir 655360 = 5 × 2^17. Nas potências de dois, k=16/24 e k=32/48 geram as mesmas folhas; esse tamanho adicional produz folhas de 20 e 40 elementos para k=24 e 48 e permite distinguir esses pares. Seus oito blocos serão executados após os 48 blocos originais, em ordem predefinida em `scripts/complementar.ps1`. A posição tardia desse tamanho também deve ser reconhecida como limitação.
- Perfis: aleatório por Fisher–Yates; crescente; decrescente; quase ordenado por ceil(n/100) trocas aleatórias a partir do crescente.
- Gerador: java.util.Random; sementes de ajuste 10001–10010 e de avaliação 20001–20010.
- Cada iteração medida usa uma semente, na ordem indicada. As dez sementes são repetidas nos três processos. Perfis crescente e decrescente são determinísticos: repetições não representam novas instâncias.

## Medição

Java 21, JMH 1.37, uma thread, heap inicial/máximo de 1 GiB, G1GC. Três processos JVM independentes por configuração, cinco iterações de aquecimento e dez medidas por processo. Cada iteração dura 200 ms, sujeita à granularidade de conclusão de uma operação. A semente muda entre iterações, ficando constante dentro de cada uma.

A duração de 200 ms substitui a previsão de um segundo do artigo parcial para viabilizar o estudo antes de 27/11. O piloto valida a execução e a duração; não seleciona o melhor limiar. A mudança deve constar da metodologia final e constitui uma limitação de estabilização da JVM. Não tratar 30 iterações como 30 processos independentes.

Geração, referência por Arrays.sort, cópia de restauração e verificação ficam fora do método cronometrado. @Setup(Level.Invocation) restaura o vetor antes de cada ordenação; seu custo de temporização e efeito de cache são limitações, sobretudo para entradas pequenas. O benchmark retorna o vetor para consumo pelo JMH. A corretude é verificada ao fim de cada iteração.

Blocos de perfil × fase × tamanho são embaralhados uma vez, com semente 27112026. Dentro de cada bloco o JMH define a ordem das variantes. Essa randomização parcial não elimina deriva térmica. Não excluir observações por conveniência. Guardar os logs e rawData do JMH.

O modo de energia observado é Equilibrado; não alterá-lo durante a coleta. Registrar disponibilidade de energia e condições de execução, sem afirmar que temperatura ou atividades concorrentes foram controladas ou medidas quando não houver evidência.

### Registro de preparação (26/11, durante o início da coleta)

A instalação das ferramentas de análise terminou durante os primeiros dois blocos (crescente/ajuste/1048576 e aleatório/avaliação/262144). Esses dois blocos serão repetidos após o término da coleta, preservando os arquivos originais em `resultados/preparacao/`. A decisão é motivada pela atividade concorrente conhecida de instalação, antes da análise comparativa e seleção dos limiares. O conjunto principal usará as repetições; os resultados de preparação permanecerão disponíveis para sensibilidade. As demais tarefas intensivas de renderização e compilação de documentos serão realizadas depois da coleta.

## Operações e memória

Execuções separadas contam somente comparações de chaves e escritas em vetor/buffer, incluindo as n escritas de cada arraycopy de intercalação. Não contar leituras, índices nem a cópia de restauração. Validar instrumentação contra a biblioteca e os casos de contagem conhecida. Buffer: 4n bytes de conteúdo; vetor de entrada: 4n bytes. Cabeçalhos de objetos, bases do benchmark e heap total da JVM não são memória exclusiva do algoritmo. Pilha O(1+log(n/k)).

## Análise predefinida

Publicar médias por processo, mediana das três médias, quartis e dados por iteração. Escolher k pela menor mediana das médias por processo no ajuste, com preferência pelo menor em empate exato; excluir PURO da escolha. Avaliar a escolha nas sementes reservadas, mesmo que outro limiar vença na avaliação. Speedup = tempo PURO / tempo híbrido. Não escolher novamente usando os dados reservados.

Para k fixo, produzir tempo × n, t/(n log2 n), ajuste por mínimos quadrados t=a n log2 n+b n+c e resíduos. O ajuste é descritivo e não demonstra a complexidade. Reportar R² com cautela devido aos seis pontos e três parâmetros. Confrontar também as operações e reconhecer ruído, JIT, cache não medido, execução em uma única máquina e seleção de parâmetros.

## Reprodução

`mvn clean verify package`; `powershell -File scripts/executar.ps1 -Modo piloto`; depois `-Modo final` e `-Modo contagens`. Não executar coletas concorrentes. A análise utiliza Python, numpy, scipy e matplotlib, com dependências registradas. Registrar o hash do JAR e versões antes da coleta; não substituir o JAR enquanto ela estiver em andamento.
