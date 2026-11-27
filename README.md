# Merge Sort híbrido com Insertion Sort

Estudo teórico e experimental do efeito do limiar de troca entre Merge Sort e Insertion Sort, realizado na disciplina de Análise e Projeto de Algoritmos do CESUPA. Eixo principal: divisão e conquista (E4); eixo secundário: complexidade (E1).

**Integrantes:** Felipe Gabriel Souza Libório; Felipe Vieira Brazão e Silva; Gabriel Coelho Goes; João Ricardo Silva de Almeida.

## Entregas

| Documento | Localização |
|---|---|
| Artigo final, modelo SBC | [PDF](entrega/segundo-bimestre/artigo-final.pdf) |
| Seminário final de 15 minutos | [PowerPoint editável](entrega/segundo-bimestre/apresentacao-final.pptx) · [PDF](entrega/segundo-bimestre/apresentacao-final.pdf) |
| Roteiro dividido entre os quatro integrantes | [PDF](entrega/segundo-bimestre/roteiro-seminario.pdf) |
| Artigo parcial do primeiro bimestre | [PDF](entrega/primeiro-bimestre/artigo-parcial.pdf) |
| Matriz de referências corrigida | [XLSX](entrega/primeiro-bimestre/matriz-referencias.xlsx) · [PDF](entrega/primeiro-bimestre/matriz-referencias.pdf) |

O artigo final apresenta resultados medidos, discussão, conclusão e declaração de uso de IA. O artigo parcial permanece como registro do planejamento do primeiro bimestre. A matriz usa referências no padrão SBC; o contador de artigos revisados por pares exclui R04, cuja revisão editorial não foi confirmada. R05–R10 sustentam a cota de seis artigos.

## Comparação

O algoritmo recebe um vetor `int[]` e o ordena de forma estável, em ordem não decrescente, usando um buffer distinto e pré-alocado. PURO usa caso-base de comprimento um; H1, H4, H8, H16, H24, H32, H48 e H64 usam inserção até o limiar indicado. PURO e H1 executam o mesmo código e servem como controle de equivalência. A intercalação não ignora trechos já ordenados, não alterna buffers e não detecta runs.

Para `1 ≤ k ≤ n`, o custo de pior caso é `Θ(n log(n/k) + nk)`. Para k constante, permanece `Θ(n log n)`. O buffer requer `Θ(n)` de espaço auxiliar, além da pilha logarítmica. Uma escrita de elemento no vetor ou buffer é contada como movimentação; comparações contam apenas chaves.

Nos tamanhos potência de dois, H16/H24 e H32/H48 geram as mesmas folhas. O tamanho adicional 655.360 distingue esses pares. Diferenças temporais entre algoritmos equivalentes devem ser interpretadas como variabilidade de medição.

## Ambiente medido

- AMD Ryzen 5 7520U, 8 GB de RAM instalados, Windows 11 Home Single Language, compilação 26200, modo de energia Equilibrado.
- Eclipse Temurin OpenJDK 21.0.13.1+2-LTS; JMH 1.37; Maven 3.9.9.
- Uma thread, G1GC, heap inicial/máximo de 1 GiB.
- Três processos JVM por configuração; cinco iterações de aquecimento e dez medidas, com duração solicitada de 200 ms por iteração.

O [protocolo](documentacao/protocolo-segundo-bimestre.md) registra o desenho, as mudanças em relação à versão parcial e as limitações. Metadados e hashes estão em [resultados/final](resultados/final). O protocolo e a inclusão do tamanho adicional foram publicados antes da análise dos resultados.

Os fontes Java medidos na campanha principal correspondem à revisão [a4c1dbd](https://github.com/felipebrazao/mergesort-hibrido/tree/a4c1dbd01517f176f30437657a4ccb464818ad76/src). O manifesto `codigo-medido.json` e `proveniencia-codigo.json` identificam os arquivos e o JAR utilizados. A campanha complementar abaixo possui seu próprio commit e JAR; a rotina de ordenação mantém a mesma implementação.

## Instâncias e análise

Sete tamanhos: 1.024, 4.096, 16.384, 65.536, 262.144, 655.360 e 1.048.576. Quatro perfis: permutação aleatória por Fisher–Yates, crescente, decrescente e quase ordenado por `ceil(n/100)` trocas aleatórias. O gerador usa `java.util.Random`.

As sementes 10001–10010 pertencem ao ajuste; 20001–20010, à avaliação. Cada iteração medida usa uma semente, repetindo a sequência nos três processos. Nos perfis determinísticos, sementes diferentes não criam novas instâncias. Restauração e verificação ficam fora do método cronometrado. As contagens são executadas separadamente.

São 504 configurações, 1.512 processos e 15.120 iterações medidas na coleta principal. A mediana das três médias por processo é o indicador principal. O limiar é escolhido somente no ajuste e mantido na avaliação. Os scripts publicam também médias por processo, quartis, amplitudes e observações por iteração. Os ajustes `t(n)=a n log₂n+b n+c` são descritivos e incluem resíduos; não constituem prova de complexidade.

Os dois blocos inicialmente afetados pela instalação das ferramentas foram repetidos por decisão documentada antes da análise. Os originais estão em [resultados/preparacao](resultados/preparacao). Os scripts não retiram amostras com base no resultado observado.

## Compilar e testar no Windows

Requisitos: Git, Maven e PowerShell. O JDK pode ser preparado na pasta local `.ferramentas`, ignorada pelo Git. O script baixa a versão registrada e confere SHA-256, sem modificar o Java do sistema.

```powershell
git clone https://github.com/felipebrazao/mergesort-hibrido.git
cd mergesort-hibrido
```

```powershell
Set-ExecutionPolicy -Scope Process Bypass
. .\scripts\preparar-java.ps1
mvn clean verify
```

O comando executa os sete grupos de testes e gera `target/benchmarks.jar`. A suíte inclui enumeração exaustiva de vetores de comprimento até oito sobre {-1,0,1}, duplicatas, extremos, estabilidade com identidades, casos de contagem conhecida e comparação com `Arrays.sort`. O registro da execução utilizada está em [documentacao/evidencias/testes-segundo-bimestre.txt](documentacao/evidencias/testes-segundo-bimestre.txt).

## Repetir os experimentos

Para uma campanha nova, arquive os dados publicados de `resultados/final` antes de iniciar. O modo final retoma blocos completos já existentes; uma pasta com os dados publicados faz com que esses blocos sejam reutilizados. Não execute dois benchmarks simultaneamente. Use alimentação externa, evite suspensão e mantenha o mesmo modo de energia e atividades concorrentes reduzidas. O tempo total depende da máquina e pode exceder uma hora.

```powershell
. .\scripts\preparar-java.ps1
.\scripts\registrar-ambiente.ps1
.\scripts\executar.ps1 -Modo piloto
.\scripts\executar.ps1 -Modo final
.\scripts\complementar.ps1
.\scripts\executar.ps1 -Modo contagens
```

O modo final executa os seis tamanhos originais. `complementar.ps1` mede os oito blocos do tamanho 655.360 com o mesmo JAR. `contagens.jsh`, chamado pelo modo contagens, cobre os sete tamanhos. A rotina `repetir-preparacao.ps1` documenta a repetição específica da campanha publicada e não é necessária quando não há instalação concorrente. O orquestrador `concluir-coleta.ps1` foi usado para a sequência da coleta original; não substitui o arquivamento dos dados ao iniciar uma campanha nova.

Para exportar uma instância em CSV:

```powershell
jshell -R-Dn=1024 -R-Dperfil=aleatorio -R-Dsemente=10001 --class-path target/benchmarks.jar scripts/gerar-instancia.jsh
```

## Reproduzir tabelas e gráficos

Python 3.12 foi utilizado. Os dois pacotes necessários à análise são numpy e matplotlib; as demais dependências de `requirements.txt` dão suporte à preparação dos documentos.

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python scripts/analisar.py
```

O analisador valida a existência das 504 configurações e das dez iterações em cada um dos três processos, verifica equivalências nas contagens e gera:

- `resultados/analise/iteracoes.csv`: tempos por processo, iteração e semente;
- `medias-processos.csv` e `resumo-configuracoes.csv`: resumos sem tratar iterações como processos independentes;
- `limiares-reservados.csv`: escolhas de ajuste e resultados reservados;
- `ajustes.csv` e `residuos.csv`: coeficientes e diferenças entre tempos observados e ajustados;
- `operacoes-resumo.csv`, `integridade-dados.csv` e `sintese.json`;
- figuras PDF e PNG em `artigo/figuras`.

Arquivos de tempo e contagem brutos ficam em `resultados/final`. Logs do piloto são exploratórios e não integram as tabelas finais. Perfis de cache e GC não foram coletados; temperatura e frequência efetiva não foram instrumentadas. Diferenças pequenas, inclusive entre PURO e H1, não são apresentadas como significância estatística ou como ganho universal.

## Reproduzir a extensão da faixa de limiares

A campanha independente está em `resultados/complementar-limiares/`, incluindo ambiente, commit, SHA-256 do JAR, ordem dos blocos, logs, contagens e análise. O [protocolo complementar](documentacao/protocolo-complementar-limiares.md) registra as escolhas antes da coleta. `resultados/final` e `resultados/analise` permanecem intactos; `preservacao-principal.json` registra seus 131 arquivos locais byte a byte. `preservacao-principal-git.json` registra a mesma campanha no formato publicado pelo Git; 16 arquivos diferem somente por finais de linha. A validação aceita um snapshot completo ou o outro, sem reescrever as pastas principais.

São remedidos PURO, H32 e H64 e acrescentados H128, H256 e H512, nos sete tamanhos, quatro perfis e duas fases: 336 configurações, 1008 processos e 10080 iterações medidas. O protocolo mantém três forks, cinco aquecimentos, dez medidas de 200 ms, uma thread e heap de 1 GiB. As contagens separadas das seis variantes totalizam 1848 execuções verificadas. PURO e H64 são referências comuns; os speedups usam sempre tempos da mesma campanha, sem comparar tempos absolutos entre as duas campanhas.

```powershell
. .\scripts\preparar-java.ps1
mvn clean verify
.\scripts\executar-limiares.ps1
python scripts/normalizar-limiares.py
python scripts/analisar-limiares.py
```

O script de coleta exige alimentação externa e modo Equilibrado, impede suspensão e confere o JAR entre blocos. Para retomar uma coleta, usar o mesmo commit e JAR; para uma campanha nova, arquivar toda a pasta complementar antes de medir. A análise precisa das mesmas dependências Python da análise principal. A normalização altera somente codificação e finais de linha da pasta complementar; nenhum valor medido é modificado.

Os produtos estão em `resultados/complementar-limiares/analise/`: `speedup-por-limiar.csv` contém todos os candidatos em ambas as fases; `limiares-reservados.csv` registra o menor k por mediana no ajuste e seu speedup na avaliação; `medias-processos.csv` e `iteracoes.csv` preservam o detalhamento; `operacoes-resumo.csv` apresenta as contagens; `speedup-limiares.pdf` e `.png` mostram a curva para n=1048576. As bordas k=32 e k=512 são identificadas explicitamente: um vencedor em uma borda não delimita um ótimo interno. Nenhum mínimo observado é tratado como ótimo universal ou como evidência de significância estatística.

Na extensão, o aleatório apresentou mínimo interno nos sete tamanhos em ambas as fases. O crescente manteve H512 como vencedor nos sete tamanhos; o quase ordenado apresentou mínimos internos em dois tamanhos no ajuste e três na avaliação, permanecendo em H512 nos demais. Portanto, a faixa ampliada delimita mínimos observados no aleatório, mas não resolve integralmente o quase ordenado nem o crescente. Em n=1048576, os k escolhidos no ajuste foram 256, 512, 32 e 512, respectivamente para aleatório, crescente, decrescente e quase ordenado; seus speedups na avaliação foram 1,19, 3,46, 2,28 e 1,72. No aleatório desse tamanho, a menor mediana descritiva da avaliação foi H128; a escolha H256 foi mantida para não reutilizar a avaliação como ajuste.

## Editar e compilar o artigo

`artigo/artigo-final.tex` é o documento final, `artigo/artigo-parcial.tex` preserva o primeiro bimestre e `artigo/referencias.bib` contém as dez referências. Os estilos SBC são mantidos sem alteração. No Overleaf, carregar os arquivos dessa pasta e suas figuras e selecionar `artigo-final.tex`.

```text
pdflatex artigo-final.tex
bibtex artigo-final
pdflatex artigo-final.tex
pdflatex artigo-final.tex
```

Alternativa: `tectonic artigo-final.tex`. O artigo atual contém revisões manuais e a extensão dos limiares. **Não executar `scripts/preparar-artigo.py` para reconstruí-lo:** esse gerador histórico usa somente a versão parcial e a análise principal e sobrescreve as revisões posteriores. Compilar diretamente o LaTeX preserva o texto atual. `scripts/gerar-matriz-pdf.py` atualiza o PDF da matriz a partir do XLSX corrigido e recompõe o anexo do artigo parcial.

Os estilos `sbc-template.sty` e `sbc.bst` foram obtidos da [cópia mantida pela UEFS](https://github.com/uefs/sbc-template-latex), também distribuída como [modelo SBC no SBGames](https://www.sbgames.org/arquivos/Template_SBC/template-latex/). A codificação dos comentários do arquivo de estilo foi convertida para UTF-8 no primeiro bimestre, preservando a formatação do template.

## Organização

```text
src/main/java/        Algoritmos, gerador, contagens e JMH
src/test/java/        Testes automatizados
scripts/             Preparação, coleta, análise e documentos
resultados/          Dados brutos, logs e análise reproduzível
artigo/              LaTeX, bibliografia SBC e figuras
documentacao/        Protocolo, fontes e evidências
entrega/             Arquivos finais dos dois bimestres
```

As fontes dos estilos SBC, as leituras e a qualificação dos veículos permanecem documentadas em [documentacao](documentacao). O uso de IA para apoio à redação, implementação, análise e preparação dos arquivos está declarado no artigo.
