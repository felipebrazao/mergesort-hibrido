# Verificação da qualificação dos veículos

Consulta realizada em 11/10/2026. Resultados incorporados em [matriz em XLSX](../entrega/primeiro-bimestre/matriz-referencias.xlsx) e [matriz em PDF](../entrega/primeiro-bimestre/matriz-referencias.pdf).

| Referências | Veículo | Resultado | Base e recorte |
|---|---|---|---|
| R01–R03 | Livros de Sedgewick/Wayne, Cormen et al. e McGeoch | Não se aplica | Fora do escopo das duas bases consultadas |
| R04 | ACM SIGACT News | Não localizado nos recortes consultados | CAPES; detalhes abaixo |
| R05 | Software: Practice and Experience | A2 | Qualis Periódicos 2021–2024; consulta da área Computação |
| R06 | Journal of Algorithms | Não localizado nos recortes consultados | CAPES; detalhes abaixo |
| R07–R08 | European Symposium on Algorithms — ESA | A | ICORE 2026; área 4613, Theory of computation |
| R09 | ALENEX | A | ICORE 2026; área 4613, Theory of computation |
| R10 | Nature | A1 | Qualis Periódicos 2021–2024; consulta da área Computação |

## CAPES: fonte e reprodução

[Consulta pública Qualis Periódicos — Plataforma Sucupira](https://sucupira-legado.capes.gov.br/sucupira/public/consultas/coleta/veiculoPublicacaoQualis/listaConsultaGeralPeriodicos.jsf).

Selecionar o evento de classificação **2021–2024**, marcar o filtro de área **Computação** e pesquisar cada ISSN. A classificação resulta do formulário; o endereço sozinho não conserva os filtros. Os registros extraídos estão em [consultas-qualis.json](evidencias/consultas-qualis.json).

Linhas retornadas, na ordem das colunas ISSN, título, área de avaliação, classificação e área-mãe:

| ISSN | Título retornado | Área de avaliação | Estrato | Área-mãe |
|---|---|---|---|---|
| 0038-0644 | SOFTWARE, PRACTICE & EXPERIENCE (PRINT) | COMPUTAÇÃO | A2 | COMPUTAÇÃO |
| 1097-024X | SOFTWARE: PRACTICE AND EXPERIENCE | COMPUTAÇÃO | A2 | COMPUTAÇÃO |
| 0028-0836 | NATURE (LONDON) | COMPUTAÇÃO | A1 | BIODIVERSIDADE |

O ISSN eletrônico de Nature, **1476-4687**, não retornou registro no mesmo recorte. O A1 foi confirmado pelo ISSN impresso 0028-0836. Área de avaliação usada na consulta e área-mãe são campos diferentes; a área-mãe Biodiversidade não invalida a linha retornada na consulta de Computação.

Para **SIGACT News**, foram pesquisados 0163-5700 e 1943-5827. Para **Journal of Algorithms**, 0196-6774 e 1090-2678. Nenhum dos quatro ISSNs retornou linha nos recortes:

- 2021–2024, com filtro de área Computação;
- 2021–2024, sem filtro de área;
- 2017–2020, sem filtro de área;
- 2013–2016, sem filtro de área.

Os resultados adicionais estão em [consultas-qualis-historico.json](evidencias/consultas-qualis-historico.json). As respostas HTML temporárias foram removidas; os registros preservam ISSN, ciclo, filtro de área, linhas retornadas e URL da consulta. A anotação é **não localizado nos recortes consultados**, sem atribuição de estrato. Isso não prova que os veículos nunca tiveram classificação, nem determina por si só a qualidade dos artigos. Não foi atribuído estrato histórico de outro ciclo à classificação recente.

## Conferências: fonte e identificação

- **ESA — A, ICORE2026:** [listagem oficial ICORE](https://portal.core.edu.au/conf-ranks/?by=all&page=1&sort=dfor1&source=all). Linha: European Symposium on Algorithms; ESA; ICORE2026; A; área 4613. A listagem é dinâmica; localizar o nome do evento se sua posição mudar.
- **ALENEX — A, ICORE2026:** [ficha oficial ICORE](https://portal.core.edu.au/conf-ranks/1870/). O portal usa o nome Workshop on Algorithm Engineering and Experiments, sigla ALENEX, com ligação ao registro DBLP do evento. A ficha informa manutenção da classificação A. Também registra A no CORE2023, mas a matriz identifica explicitamente o ciclo 2026 consultado.

ICORE é a base usada para qualificar as conferências. Seu A não deve ser convertido em A1/A2 do Qualis: são sistemas distintos. A classificação se refere à conferência, não à série editorial LIPIcs ou à editora SIAM como um todo.

## Limites e uso na entrega

O ano de publicação do artigo permanece separado do ciclo de classificação do veículo. Assim, o A2 do ciclo 2021–2024 não é apresentado como classificação de Software: Practice and Experience em 1993; o mesmo cuidado vale para ESA 2018 e ICORE 2026.

A busca documenta a qualificação do veículo. A revisão por pares é uma verificação editorial separada. R04 continua sem confirmação de revisão por pares e não é necessário para a cota de cinco artigos; a matriz identifica seis artigos de pesquisa em R05–R10. Os livros não recebem estratos de periódicos.

As ausências de resultado em R04 e R06 foram mantidas com justificativa. A decisão de exigir um estrato para toda referência depende do enunciado do professor; a busca não altera nem substitui esse requisito.
