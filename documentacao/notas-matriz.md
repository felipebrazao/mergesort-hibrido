# Matriz de referências analisada

Versão para revisão do grupo, 11/10/2026.

## Leitura informada

O grupo confirmou consulta às dez fontes e indicou R08, R09 e R10 como leituras integrais. As demais foram registradas como parciais por interpretação dessa resposta. Caso alguma tenha sido consultada apenas pelo resumo, ajustar a coluna O.

## Rastreabilidade e limites

Os livros foram sintetizados no escopo básico do tema, apoiado na consulta do grupo, no material dos autores e nas páginas das editoras. Não se declara que o assistente leu integralmente os livros. As conclusões específicas sobre os artigos foram conferidas em páginas e textos acessíveis dos editores/autores. A qualificação foi consultada em CAPES e ICORE, com ciclo, área e limites registrados em qualificacao-veiculos.md. R04 e R06 não foram localizados nos recortes consultados; isso não demonstra inexistência de classificação histórica.

O contador considera os seis artigos R05–R10 e exclui R04, cuja revisão por pares não foi confirmada. Assim, a cota não depende do status editorial de R04. As referências da matriz seguem o padrão SBC utilizado no artigo. O ano-limite 2021 do modelo foi preservado; R02, R09 e R10 são de 2022/2023 e também atendem a um corte por anos a partir de 2022.

## Lacuna proposta

A cobertura sobre cache e hierarquia de memória concentra-se em R06, R08 e R09.
R01, R05, R08 e R09 discutem hibridização ou cortes, em algoritmos e ambientes distintos.
R08 adota o limiar 24, mas isso não estabelece um valor ótimo universal.
O recorte do grupo será comparar Merge Sort puro e híbrido, variando limiar, tamanho e perfil de entrada.
A comparação manterá a mesma intercalação e evitará misturar outras otimizações ao efeito do limiar.
Serão medidos tempo, comparações e movimentações, com repetições e ambiente documentados.
A contribuição será uma avaliação reproduzível desse recorte, sem alegar ineditismo da combinação ou causalidade de cache sem medições específicas.

## Critérios do cruzamento

C4 inclui pequenos subvetores; R10 cobre rotinas pequenas, sem constituir estudo de Insertion Sort. C5 cobre cortes/extensões de runs sem exigir otimização sistemática de k. C7 exige discussão substantiva de memória/cache. As células vazias significam ausência de cobertura identificada no escopo consultado.

## R01 — Algorithms

Seções 2.1 e 2.2; material dos autores e MergeX.java.

- [Fonte 1](https://algs4.cs.princeton.edu/21elementary/)
- [Fonte 2](https://algs4.cs.princeton.edu/22mergesort/index.php)
- [Fonte 3](https://algs4.cs.princeton.edu/code/edu/princeton/cs/algs4/MergeX.java.html)

## R02 — Introduction to Algorithms

Capítulos 2 a 4, conforme consulta do grupo; edição e autoria confirmadas na editora. Síntese restrita aos resultados básicos dos componentes.

- [Fonte 1](https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/)

## R03 — A Guide to Experimental Algorithmics

Descrição e sumário oficiais; capítulos 2, 3, 4, 6 e 7 como apoio à consulta do grupo.

- [Fonte 1](https://www.cambridge.org/core/books/guide-to-experimental-algorithmics/CDB0CB718F6250E0806C909E1D3D1082)

## R04 — Big Omicron and big Omega and big Theta

Artigo clássico indicado no enunciado; referência e DOI conferidos. Definições corroboradas por R01 e R02.

- [Fonte 1](https://doi.org/10.1145/1008328.1008329)
- [Fonte 2](https://sucupira-legado.capes.gov.br/sucupira/public/consultas/coleta/veiculoPublicacaoQualis/listaConsultaGeralPeriodicos.jsf)

## R05 — Engineering a sort function

Seções sobre inserção, programa final e certificação; especialmente pp. 1259–1260 sobre parâmetros e pilha.

- [Fonte 1](https://onlinelibrary.wiley.com/doi/abs/10.1002/spe.4380231105)
- [Fonte 2](https://gallium.inria.fr/~maranget/X/421/09/bentley93engineering.pdf)
- [Fonte 3](https://sucupira-legado.capes.gov.br/sucupira/public/consultas/coleta/veiculoPublicacaoQualis/listaConsultaGeralPeriodicos.jsf)

## R06 — The influence of caches on the performance of sorting

Versão de periódico, 1999; resumo, seções sobre Merge Sort e avaliação. Não confundir com a versão SODA 1997.

- [Fonte 1](https://doi.org/10.1006/jagm.1998.0985)
- [Fonte 2](https://www.cs.auckland.ac.nz/~mcw/Teaching/refs/sorting/ladner-lamarca-cach-sorting.pdf)
- [Fonte 3](https://sucupira-legado.capes.gov.br/sucupira/public/consultas/coleta/veiculoPublicacaoQualis/listaConsultaGeralPeriodicos.jsf)

## R07 — On the Worst-Case Complexity of TimSort

Resumo, introdução e teoremas de complexidade; referência à versão estudada em 2018.

- [Fonte 1](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2018.4)
- [Fonte 2](https://portal.core.edu.au/conf-ranks/?by=all&page=1&sort=dfor1&source=all)

## R08 — Nearly-Optimal Mergesorts: Fast, Practical Sorting Methods That Optimally Adapt to Existing Runs

Seções de análise e seção 4.1, p. 63:11, para o limiar 24.

- [Fonte 1](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2018.63)
- [Fonte 2](https://drops.dagstuhl.de/opus/volltexte/2018/9526/pdf/LIPIcs-ESA-2018-63.pdf)
- [Fonte 3](https://portal.core.edu.au/conf-ranks/?by=all&page=1&sort=dfor1&source=all)

## R09 — Multiway Powersort

Seções 3–5; apêndice A.3 para extensão de runs e pilha. Citada a publicação ALENEX 2023, não o preprint de 2022.

- [Fonte 1](https://epubs.siam.org/doi/10.1137/1.9781611977561.ch16)
- [Fonte 2](https://www.wild-inter.net/publications/cawley-gelling-nebel-smith-wild-2023.pdf)
- [Fonte 3](https://portal.core.edu.au/conf-ranks/1870/)

## R10 — Faster sorting algorithms discovered using deep reinforcement learning

Texto principal, discussão de fixed/variable sort e seção Libc++ sort patch.

- [Fonte 1](https://www.nature.com/articles/s41586-023-06004-9)
- [Fonte 2](https://sucupira-legado.capes.gov.br/sucupira/public/consultas/coleta/veiculoPublicacaoQualis/listaConsultaGeralPeriodicos.jsf)

## Próxima etapa: artigo parcial

O PDF inclui uma proposta de delimitação e de metodologia. Esses parâmetros ainda são planejamento; não há implementação nem resultados experimentais nesta entrega. A fórmula de custo com k variável é uma dedução própria que deve ser demonstrada no artigo. Incluir declaração de uso de IA para pesquisa assistida, síntese, estruturação e revisão, conforme uso efetivo.
