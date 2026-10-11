# Dez fontes para análise — ordenação híbrida

Seleção bibliográfica para leitura pelo grupo. Dados de publicação verificados nas páginas dos editores e autores em 11/10/2026. O grupo informou leitura integral de R08, R09 e R10; as demais estão registradas como parciais na matriz final.

Composição: três livros, seis artigos em periódicos/conferências de pesquisa e um artigo clássico da SIGACT News. Para a cota de cinco artigos revisados por pares, utilizar os seis artigos R05–R10, sem depender do status editorial de R04. R02, R09 e R10 são de 2022/2023. As fontes clássicas R04 e R05 apoiam o requisito de trabalho seminal/clássico.

R01, R02 e R03 apoiam a definição do algoritmo e do experimento. Os níveis efetivos de leitura estão registrados na matriz final.

## R01 — Algorithms (2011)

SEDGEWICK, Robert; WAYNE, Kevin. Algorithms. 4. ed. Addison-Wesley, 2011.

[Registro da publicação](https://www.informit.com/store/algorithms-9780321573513)

[Material para leitura / página de apoio](https://algs4.cs.princeton.edu/22mergesort/index.php)

**Uso previsto:** Seção 2: Merge Sort e Insertion Sort; seção 3: implementação da combinação e escolha do limiar.

Prioridade alta. Ler as seções 2.1 e 2.2 e examinar MergeX. O material complementar dos autores descreve explicitamente a troca para Insertion Sort em subvetores pequenos. O site é apoio à leitura do livro, não uma referência adicional da cota.

## R02 — Introduction to Algorithms (2022)

CORMEN, Thomas H.; LEISERSON, Charles E.; RIVEST, Ronald L.; STEIN, Clifford. Introduction to Algorithms. 4. ed. MIT Press, 2022.

[Registro da publicação](https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/)

**Uso previsto:** Seção 2: análise assintótica, Insertion Sort, Merge Sort e recorrências.

Prioridade alta. Concentrar a leitura nos capítulos 2 a 4. A página indicada confirma a edição; o livro completo pode exigir biblioteca ou acesso institucional. Publicação recente, mas não artigo científico.

## R03 — A Guide to Experimental Algorithmics (2012)

MCGEOCH, Catherine C. A Guide to Experimental Algorithmics. Cambridge University Press, 2012. DOI: 10.1017/CBO9780511843747.

[Registro da publicação](https://www.cambridge.org/core/books/a-guide-to-experimental-algorithmics/CDB0CB718F6250E0806C909E1D3D1082)

**Uso previsto:** Seção 3: desenho experimental, medição de tempo, geração de entradas e análise dos dados.

Prioridade alta. Consultar os capítulos 2, 3, 4 e 7. A página da editora oferece descrição e sumário; acesso ao conteúdo completo pode exigir biblioteca.

## R04 — Big Omicron and big Omega and big Theta (1976)

KNUTH, Donald E. Big Omicron and big Omega and big Theta. ACM SIGACT News, v. 8, n. 2, p. 18–24, 1976. DOI: 10.1145/1008328.1008329.

[Registro da publicação](https://doi.org/10.1145/1008328.1008329)

**Uso previsto:** Seção 2: definições e uso rigoroso de O, Ω e Θ; referência clássica do eixo E1.

Candidato à leitura integral. É o clássico sugerido pelo próprio enunciado. Não depender dele para completar os cinco artigos revisados por pares, pois a revisão editorial do item não foi confirmada nesta seleção.

## R05 — Engineering a sort function (1993)

BENTLEY, Jon L.; MCILROY, M. Douglas. Engineering a sort function. Software: Practice and Experience, v. 23, n. 11, p. 1249–1265, 1993. DOI: 10.1002/spe.4380231105.

[Registro da publicação](https://onlinelibrary.wiley.com/doi/abs/10.1002/spe.4380231105)

[Material para leitura / página de apoio](https://gallium.inria.fr/~maranget/X/421/09/bentley93engineering.pdf)

**Uso previsto:** Seções 2 e 3: engenharia de algoritmos de ordenação e construção de testes de desempenho.

Candidato à leitura integral. Trata de qsort/Quicksort; usar como apoio metodológico à otimização e aos testes, sem atribuir suas conclusões diretamente ao Merge Sort híbrido.

## R06 — The influence of caches on the performance of sorting (1999)

LAMARCA, Anthony; LADNER, Richard E. The influence of caches on the performance of sorting. Journal of Algorithms, v. 31, n. 1, p. 66–104, 1999. DOI: 10.1006/jagm.1998.0985.

[Registro da publicação](https://doi.org/10.1006/jagm.1998.0985)

[Material para leitura / página de apoio](https://homes.cs.washington.edu/~ladner/cache.html)

**Uso previsto:** Seção 2: hierarquia de memória; seção 3: fatores que afetam o tempo além da ordem assintótica.

Prioridade alta. Estuda caches e inclui Merge Sort. Os dados de hardware são históricos; não transferir tempos ou ganhos diretamente para a máquina do grupo. A página do autor distingue a versão de conferência de 1997 da versão de periódico de 1999; não contar ambas como estudos independentes.

## R07 — On the Worst-Case Complexity of TimSort (2018)

AUGER, Nicolas; JUGÉ, Vincent; NICAUD, Cyril; PIVOTEAU, Carine. On the Worst-Case Complexity of TimSort. In: 26th Annual European Symposium on Algorithms (ESA 2018). LIPIcs, v. 112, p. 4:1–4:13, 2018. DOI: 10.4230/LIPIcs.ESA.2018.4.

[Registro da publicação](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2018.4)

**Uso previsto:** Seção 2: ordenação adaptativa e relação entre sequências já ordenadas e complexidade.

Candidato à leitura integral, 13 páginas e PDF aberto na página. TimSort é uma abordagem relacionada; não é equivalente ao Merge Sort recursivo com limiar fixo.

## R08 — Nearly-Optimal Mergesorts: Fast, Practical Sorting Methods That Optimally Adapt to Existing Runs (2018)

MUNRO, J. Ian; WILD, Sebastian. Nearly-Optimal Mergesorts: Fast, Practical Sorting Methods That Optimally Adapt to Existing Runs. In: 26th Annual European Symposium on Algorithms (ESA 2018). LIPIcs, v. 112, p. 63:1–63:16, 2018. DOI: 10.4230/LIPIcs.ESA.2018.63.

[Registro da publicação](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2018.63)

**Uso previsto:** Seção 2: Peeksort/Powersort e entradas parcialmente ordenadas; seção 3: desenho da comparação experimental.

Prioridade alta e candidato à leitura integral, 16 páginas e PDF aberto. Comparar o aproveitamento de runs com o recorte mais simples do grupo; não alegar que a proposta do grupo substitui ou supera esses algoritmos sem experimentos.

## R09 — Multiway Powersort (2023)

CAWLEY GELLING, William; NEBEL, Markus E.; SMITH, Benjamin; WILD, Sebastian. Multiway Powersort. In: 2023 Proceedings of the Symposium on Algorithm Engineering and Experiments (ALENEX). SIAM, p. 190–200, 2023. DOI: 10.1137/1.9781611977561.ch16.

[Registro da publicação](https://epubs.siam.org/doi/10.1137/1.9781611977561.ch16)

[Material para leitura / página de apoio](https://www.wild-inter.net/publications/cawley-gelling-nebel-smith-wild-2023)

**Uso previsto:** Seção 2: pesquisa recente sobre intercalação adaptativa e custos de movimentação de memória.

Artigo recente. A página do coautor disponibiliza PDF e código. Aborda intercalação de múltiplas sequências; a contribuição para o artigo do grupo é contextual e comparativa, sem exigir sua implementação.

## R10 — Faster sorting algorithms discovered using deep reinforcement learning (2023)

MANKOWITZ, Daniel J. et al. Faster sorting algorithms discovered using deep reinforcement learning. Nature, v. 618, p. 257–263, 2023. DOI: 10.1038/s41586-023-06004-9.

[Registro da publicação](https://www.nature.com/articles/s41586-023-06004-9)

**Uso previsto:** Introdução e seção 2: contexto recente de otimização de rotinas pequenas de ordenação.

Artigo recente de acesso aberto. Trata de rotinas de ordenação descobertas com aprendizado por reforço; não estabelece um limiar ótimo para Merge Sort com Insertion Sort e não exige que o grupo trabalhe com IA.

## Ao ler cada fonte

Registrar as páginas/seções consultadas, a versão exata do algoritmo, entrada e saída, hipóteses da análise, complexidade de tempo e espaço, metodologia de validação, resultados e limitações. Distinguir conteúdo demonstrado pela fonte de interpretação do grupo. Não transportar garantias de TimSort/Powersort para a combinação recursiva Merge Sort + Insertion Sort sem análise própria.

Os livros podem exigir acesso institucional. A página complementar de Sedgewick e Wayne facilita a primeira leitura, mas citar o livro pressupõe consultar os trechos efetivamente usados. O corpus é uma seleção inicial: a leitura pode indicar substituição de uma fonte contextual por um estudo mais diretamente ligado ao limiar.
