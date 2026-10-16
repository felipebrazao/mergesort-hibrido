# Merge Sort híbrido

Análise teórica e experimental do Merge Sort combinado com Insertion Sort, avaliando como o limiar de troca afeta o desempenho em diferentes tamanhos e perfis de entrada.

Projeto da disciplina de Análise e Projeto de Algoritmos do **Centro Universitário do Estado do Pará — CESUPA**. Eixo principal: divisão e conquista (E4); eixo secundário: complexidade de algoritmos (E1).

## Integrantes

- Felipe Gabriel Souza Libório
- Felipe Vieira Brazão e Silva
- Gabriel Coelho Goes
- João Ricardo Silva de Almeida

## Documentos do primeiro bimestre

- [Artigo parcial — PDF, 6 páginas](entrega/primeiro-bimestre/artigo-parcial.pdf)
- [Artigo com a matriz anexa — PDF, 19 páginas](entrega/primeiro-bimestre/artigo-com-anexo.pdf)
- [Matriz de referências — Excel](entrega/primeiro-bimestre/matriz-referencias.xlsx)
- [Matriz de referências — PDF](entrega/primeiro-bimestre/matriz-referencias.pdf)

O artigo contém fundamentação, comparação da literatura e metodologia prevista. A implementação e os resultados experimentais serão desenvolvidos no segundo bimestre.

## Organização

```text
artigo/                       Texto editável, bibliografia e estilos SBC
documentacao/                 Fontes, análise da literatura e ambiente previsto
  evidencias/                 Registros das consultas de qualificação dos veículos
entrega/primeiro-bimestre/     PDFs finais e matriz em Excel
```

## Pesquisa e ambiente

Pergunta: como o limiar de troca para Insertion Sort afeta o desempenho do Merge Sort híbrido em entradas de diferentes tamanhos e graus de ordenação?

O estudo prevê comparar variantes com a mesma intercalação, medindo tempo, comparações e movimentações. O ambiente planejado utiliza Java 21 e JMH em um computador com AMD Ryzen 5 7520U, 8 GB de RAM e Windows 11.

- [Ambiente experimental](documentacao/ambiente-experimental.md)
- [Dez fontes bibliográficas](documentacao/fontes.md)
- [Notas da matriz e delimitação](documentacao/notas-matriz.md)
- [Verificação da qualificação dos veículos](documentacao/qualificacao-veiculos.md)

## Editar o artigo

Os arquivos LaTeX estão na pasta [artigo](artigo/). `artigo-parcial.tex` contém o texto e `referencias.bib` contém as dez referências. Os IDs R01–R10 correspondem à matriz; as citações são apresentadas no padrão autor–ano SBC.

No Overleaf, carregar os quatro arquivos de `artigo/` e selecionar `artigo-parcial.tex` como documento principal. Utilizar pdfLaTeX ou XeLaTeX com BibTeX. O texto está em UTF-8.

Com uma distribuição LaTeX instalada, também é possível compilar dentro de `artigo/`:

```text
pdflatex artigo-parcial.tex
bibtex artigo-parcial
pdflatex artigo-parcial.tex
pdflatex artigo-parcial.tex
```

Alternativas: `latexmk -pdf artigo-parcial.tex` ou `tectonic artigo-parcial.tex`. Os arquivos auxiliares e o PDF gerado nessa pasta são ignorados pelo Git. Após revisar uma nova versão, atualizar os PDFs em `entrega/primeiro-bimestre/`.

Os estilos `sbc-template.sty` e `sbc.bst` são necessários para compilar o artigo. Foram obtidos da [cópia mantida pela UEFS](https://github.com/uefs/sbc-template-latex), também distribuída como [modelo SBC no SBGames](https://www.sbgames.org/arquivos/Template_SBC/template-latex/). Apenas a codificação dos comentários de `sbc-template.sty` foi convertida de Latin-1 para UTF-8, sem alteração da formatação.

Para consultar as dez referências no Excel, abrir a aba **Matriz Analítica**. A planilha está configurada para abrir nessa aba; instruções, cruzamento e verificação permanecem disponíveis nas outras abas.

A declaração de uso de IA consta do artigo. A revisão final do conteúdo cabe aos integrantes do grupo.
