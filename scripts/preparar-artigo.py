"""Monta o artigo final a partir das tabelas efetivamente medidas e da fundamentação existente."""
from pathlib import Path
import json,csv,re
ROOT=Path(__file__).resolve().parents[1]
S=json.loads((ROOT/'resultados/analise/sintese.json').read_text(encoding='utf-8'))
base=(ROOT/'artigo/artigo-parcial.tex').read_text(encoding='utf-8')
fmt=lambda x:f'{x:.2f}'.replace('.',',')
sci=lambda x:f'{x:.3g}'
title='O efeito do limiar de troca no Merge Sort híbrido\\\\com Insertion Sort: avaliação teórica e experimental'
base=re.sub(r'\\title\{.*?\}\s*\\author',lambda _:r'\title{'+title+'}\n\\author',base,flags=re.S)
base=base.replace(r'\usepackage{amsmath,amssymb,url}',r'\usepackage{amsmath,amssymb,url,graphicx,booktabs,array}')
resumo=(
 'Este artigo avalia como o limiar de troca entre Merge Sort e Insertion Sort afeta tempo, comparações e movimentações. '
 'Uma referência convencional e oito configurações híbridas foram implementadas em Java 21, com intercalação estável e buffer comuns. '
 'A análise de pior caso produz $\\Theta(n\\log(n/k)+nk)$, preservando $\\Theta(n\\log n)$ para limiar constante. '
 'Os experimentos com JMH usam sete tamanhos, quatro perfis e sementes disjuntas para ajuste e avaliação. '
 f'Foram medidas {S["configuracoes"]} configurações, com três processos JVM e dez iterações por processo. '
 f'O corte escolhido no ajuste apresentou menor mediana em {S["ganhos_reservados"]} de {S["total_celulas"]} combinações reservadas, com razões de tempo entre {fmt(S["speedup_min"])} e {fmt(S["speedup_max"])}. '
 'As contagens permitem interpretar o compromisso entre intercalação e inserção. '
 'Também identificamos cortes diferentes que produzem as mesmas folhas. '
 'Variação entre processos, iterações curtas e execução em um único computador limitam as conclusões. '
 'Os resultados descrevem a implementação e as instâncias avaliadas, sem estabelecer um limiar universalmente ótimo. '
 'Disponibilizamos código, dados brutos e instruções para reprodução do estudo.'
)
abstract=(
 'This paper evaluates how the threshold between Merge Sort and Insertion Sort affects running time, comparisons, and element writes. '
 'A conventional baseline and eight hybrid configurations were implemented in Java 21 with shared stable merging and buffer allocation. '
 'The worst-case analysis yields $\\Theta(n\\log(n/k)+nk)$, preserving $\\Theta(n\\log n)$ for a constant threshold. '
 'The JMH experiments use seven input sizes, four profiles, and disjoint seed sets for tuning and evaluation. '
 f'The collection covers {S["configuracoes"]} configurations with three JVM processes and ten measurements per process. '
 f'The threshold chosen on the tuning set achieved a lower median in {S["ganhos_reservados"]} of {S["total_celulas"]} reserved combinations, with time ratios ranging from {S["speedup_min"]:.2f} to {S["speedup_max"]:.2f}. '
 'Operation counts help interpret the tradeoff between merging and insertion. '
 'We also identify distinct nominal thresholds that generate identical leaves. '
 'Process variation, short iterations, and a single computer limit the conclusions. '
 'The results describe the evaluated implementation and inputs, without establishing a universally optimal cutoff. '
 'The source code, raw observations, and reproduction instructions are publicly available.'
)
for name,text in [('resumo',resumo),('abstract',abstract)]:
    assert 150<=len(text.split())<=250,(name,'fora do intervalo de 150–250 palavras',len(text.split()))
    base=re.sub(r'\\begin\{'+name+r'\}.*?\\end\{'+name+r'\}',lambda _,n=name,t=text:r'\begin{'+n+'}\n'+t+'\n'+r'\end{'+n+'}',base,flags=re.S)
intro_old='A contribuição pretendida é isolar o efeito do caso-base, sem atribuir ao limiar ganhos de outras otimizações. Não se presume um valor universalmente ótimo. A Seção 2 apresenta a fundamentação e os trabalhos relacionados; a Seção 3 descreve o estudo previsto. Esta versão contém planejamento, sem implementação ou resultados experimentais.'
intro_new='O estudo isola o efeito do caso-base, sem atribuir ao limiar ganhos de outras otimizações. Não se presume um valor universalmente ótimo. A Seção 2 apresenta a fundamentação e os trabalhos relacionados; a Seção 3 descreve a implementação e o protocolo; a Seção 4 confronta resultados e análise; a Seção 5 apresenta as conclusões e limitações.'
assert intro_old in base;base=base.replace(intro_old,intro_new)
base=base.replace('a inserção deslocará','a inserção desloca').replace('a intercalação escolherá','a intercalação escolhe').replace('que será mantida fixa aqui','mantida fixa aqui').replace('que não serão implementados','que não integram o experimento')
base=base.replace('O recorte escolhido compara apenas o caso-base, variando tamanho e perfil da entrada no mesmo equipamento.','O recorte compara o caso-base, variando tamanho e perfil da entrada no mesmo equipamento.')
base=base.replace('A matriz anexa evidencia','A matriz de referências do projeto evidencia').replace('não será possível identificar esse mecanismo','não é possível identificar esse mecanismo')
base=base.replace(r'Os $\Theta(\log(n/k))$ níveis de intercalação custam $\Theta(n)$ cada.',r'A altura da parte recursiva é $L=\lceil\log_2(n/k)\rceil$, com $L=0$ se $n=k$. Cada nível de intercalação custa no máximo $\Theta(n)$, totalizando $O(n(1+\log(n/k)))$; o termo linear adicional é absorvido por $nk\geq n$. Se $\log(n/k)\geq1$, os níveis completos também fornecem o limite inferior proporcional a $n\log(n/k)$; caso contrário, esse termo é dominado pelo custo das folhas.')

methods=r'''
\section{Metodologia}
\subsection{Implementação, corretude e instâncias}
O código foi implementado em Java 21, com JMH 1.37 e Maven. A variante convencional, denominada PURO, utiliza caso-base de comprimento até um. H1, H4, H8, H16, H24, H32, H48 e H64 utilizam Insertion Sort até o limiar indicado. PURO e H1 percorrem exatamente o mesmo código com $k=1$, constituindo um controle de equivalência. Todas as variantes compartilham intercalação binária estável e buffer pré-alocado; não há detecção de runs, alternância de buffers ou teste para dispensar intercalações. O código medido corresponde à revisão \texttt{a4c1dbd} e foi identificado por SHA-256 do JAR e dos fontes.

O procedimento a seguir explicita o algoritmo sobre um intervalo semiaberto $[l,r)$. A rotina de inserção só desloca chaves estritamente maiores; a intercalação escolhe a metade esquerda em empates.
\begin{center}
\begin{minipage}{0.92\linewidth}
\small
\begin{verbatim}
ordenar(A, B, l, r, k):
    se r-l <= k: inserir(A, l, r); retornar
    m = l + piso((r-l)/2)
    ordenar(A, B, l, m, k)
    ordenar(A, B, m, r, k)
    intercalar A[l:m] e A[m:r] em B[l:r]
    copiar B[l:r] para A[l:r]
\end{verbatim}
\end{minipage}
\end{center}
Na inserção, o prefixo anterior à posição corrente permanece ordenado e contém os mesmos elementos originais; cada deslocamento abre espaço para a chave sem perder elementos. Na intercalação, o prefixo já emitido é a sequência ordenada dos menores elementos consumidos das duas metades. Esses invariantes, a redução estrita do comprimento nas chamadas e a indução apresentada na Seção 2 justificam término, ordenação e preservação da permutação. Empates preservam a precedência das chaves, garantindo estabilidade.

Sete grupos de testes automatizados verificaram casos vazios, unitários, duplicados, extremos de inteiros, contratos do buffer, gerador, contagens conhecidas e equivalência com \texttt{Arrays.sort}. A enumeração exaustiva cobriu todos os vetores de comprimento até oito sobre $\{-1,0,1\}$. Uma versão de observação transportou identidades originais pelas mesmas regras de deslocamento e intercalação, verificando a ordem de chaves iguais separadamente. A instrumentação também foi comparada à versão sem contadores.

Os tamanhos são $1024$, $4096$, $16384$, $65536$, $262144$, $655360$ e $1048576$. Os quatro perfis são: crescente; decrescente; permutação aleatória de $0$ a $n-1$ por Fisher--Yates; e quase ordenado, obtido do crescente por $\lceil n/100\rceil$ trocas entre índices uniformes. Essa perturbação não fixa a quantidade de inversões. O gerador \texttt{java.util.Random} utiliza sementes $10001$--$10010$ no ajuste e $20001$--$20010$ na avaliação. Perfis determinísticos não passam a representar novas instâncias por repetição.

O tamanho $655360=5\cdot2^{17}$ foi acrescentado ao protocolo antes de sua medição: nos seis tamanhos que são potências de dois, H16/H24 e H32/H48 geram as mesmas folhas. No tamanho adicional, H24 admite folhas de 20 elementos e H48 de 40, distinguindo esses pares. Assim, diferenças de tempo entre variantes estruturalmente equivalentes são interpretadas como variação de execução.

\subsection{Ambiente e protocolo executado}
Os experimentos foram executados em 26/11/2026, em um computador com AMD Ryzen 5 7520U, 8 GB de RAM instalados e aproximadamente 7,28 GiB utilizáveis. O sistema foi Windows 11 Home Single Language, compilação 26200, com modo de energia Equilibrado. A JVM foi Eclipse Temurin OpenJDK 21.0.13.1+2-LTS, com G1GC, \texttt{-Xms1g -Xmx1g} e uma thread de benchmark. O registro inicial indicou alimentação externa; temperatura, frequência efetiva e exclusividade do processador não foram instrumentadas.

O JMH\footnote{\url{https://github.com/openjdk/jmh}, versão 1.37.} utilizou modo de tempo médio, em microssegundos por ordenação, três processos independentes, cinco iterações de aquecimento e dez medidas por processo. Cada iteração teve duração solicitada de 200 ms, podendo ultrapassá-la para concluir uma operação. A redução em relação ao segundo previsto na versão parcial foi registrada antes da coleta para viabilizar a execução até a entrega; o piloto conferiu funcionamento e duração, sem escolher limiares. A duração reduzida limita a estabilização e a quantidade de ordenações nas entradas maiores.

Em cada processo, as dez iterações medidas usam, na ordem, as dez sementes de sua fase; dentro de uma iteração, a instância permanece constante. Cada chamada recebe uma cópia restaurada em \texttt{@Setup(Level.Invocation)}; geração, restauração e verificação ficam fora do método medido, que retorna o vetor para consumo pelo JMH. A restauração altera o estado do cache e a temporização por invocação pode influenciar especialmente os casos pequenos. A corretude é verificada ao fim de cada iteração contra a referência da biblioteca.

Os 48 blocos originais de perfil, fase e tamanho foram embaralhados com semente 27112026. A ordem interna das variantes é definida pelo JMH, e os oito blocos do tamanho adicional foram executados ao final, em ordem publicada. Essa randomização parcial não elimina deriva térmica ou de carga. Os dois primeiros blocos foram repetidos porque a preparação das ferramentas ainda ocorria em paralelo; a decisão foi registrada antes da análise, e os dados originais permanecem no repositório. Nenhuma observação foi retirada por apresentar tempo inconveniente. Logs e dados por iteração acompanham a entrega; pausas de coleta de lixo não foram medidas por um perfilador dedicado.

\subsection{Métricas e tratamento dos dados}
O vínculo entre pergunta de pesquisa, instâncias e interpretação das métricas segue a orientação metodológica discutida por McGeoch \cite{R03}; os parâmetros específicos de execução são decisões deste estudo.

As contagens de comparações entre chaves e movimentações foram executadas separadamente da medição de tempo. Movimentação significa escrita de um elemento no vetor ou buffer, incluindo cada elemento copiado por \texttt{arraycopy}; não inclui restauração da entrada, leituras, índices ou variáveis locais. Para crescente e decrescente foi contada uma instância por tamanho, limiar e fase; para os demais perfis, dez. A memória do buffer corresponde a $4n$ bytes de conteúdo, além de $4n$ do vetor de entrada e da pilha; cabeçalhos de objetos e vetores do benchmark não são confundidos com espaço exclusivo do algoritmo.

Primeiro se calcula a média das dez iterações de cada processo; em seguida, a mediana das três médias, seus quartis e amplitude. As 30 iterações não são tratadas como 30 processos independentes. Para cada tamanho e perfil, escolhe-se a variante híbrida de menor mediana no ajuste, preferindo o menor $k$ em empate exato. Essa escolha é aplicada às sementes reservadas sem nova seleção. Para entradas determinísticas, a separação entre fases avalia repetibilidade temporal, e não generalização para novas instâncias.

O ganho relativo é $S=t_{\mathrm{PURO}}/t_{\mathrm{HIB}}$; $S>1$ indica menor tempo mediano do híbrido. Também são produzidos tempo contra $n$, $t/(n\log_2 n)$ e ajustes descritivos $t=a\,n\log_2 n+b\,n+c$ por mínimos quadrados para $k$ fixo, com resíduos. Sete pontos e três parâmetros oferecem evidência limitada; um bom ajuste não prova complexidade nem identifica mecanismos de hardware.
'''

selected=S['escolhas'];index={(r['perfil'],r['n']):r for r in selected}
ns=sorted({r['n'] for r in selected})
tab=[]
for n in ns:
    vals=[str(n)]
    for p in ['aleatorio','crescente','decrescente','quase']:
        r=index[p,n];vals.extend([str(r['k_ajuste']),fmt(r['speedup'])])
    tab.append(' & '.join(vals)+r' \\')
fittable=[]
for r in S['ajustes']:
    if r['variante']=='H24':fittable.append(' & '.join([{'aleatorio':'Aleatório','crescente':'Crescente','decrescente':'Decrescente','quase':'Quase ordenado'}[r['perfil']],sci(r['a_us']),sci(r['b_us']),sci(r['c_us']),f"{r['r2']:.4f}".replace('.',','),fmt(r['rmse_us']/1000)])+r' \\')
agreements=sum(r['k_ajuste']==r['k_melhor_avaliacao_descritivo'] for r in selected)
results=r'''
\section{Resultados e discussão}
\subsection{Integridade e controle de equivalência}
'''+f'''A coleta principal contém {S['configuracoes']} configurações: duas fases, quatro perfis, sete tamanhos e nove variantes. São {S['processos_jvm']} processos JVM e {S['iteracoes_medidas']} iterações medidas, com verificação de ordenação ao fim de cada iteração. A coleta de operações contém {S['instancias_contadas']} execuções verificadas. Os scripts rejeitam arquivos incompletos, valores não finitos e combinações duplicadas antes de gerar a análise.

PURO e H1 são funcionalmente idênticos e têm contagens iguais em todas as instâncias. Apesar disso, suas razões de tempo na avaliação variaram de {fmt(S['h1_speedup_min'])} a {fmt(S['h1_speedup_max'])}. Esse controle evidencia que diferenças temporais podem aparecer sem mudança de algoritmo. Por isso, os ganhos abaixo são descrições das medianas observadas, sem alegação de significância estatística ou de causalidade para diferenças pequenas.
'''+r'''
\subsection{Escolha do limiar e avaliação reservada}
A Tabela~\ref{tab:limiares} mostra o corte escolhido exclusivamente no ajuste e o ganho obtido na avaliação. A seleção é local ao tamanho e ao perfil: não corresponde a um único corte que possa ser usado sem conhecer a natureza da entrada.
\begin{table}[htbp]
\centering\small
\caption{Limiar escolhido no ajuste ($k$) e speedup na avaliação ($S$).}
\label{tab:limiares}
\begin{tabular}{r rr rr rr rr}
\toprule
&\multicolumn{2}{c}{Aleatório}&\multicolumn{2}{c}{Crescente}&\multicolumn{2}{c}{Decrescente}&\multicolumn{2}{c}{Quase ord.}\\
$n$&$k$&$S$&$k$&$S$&$k$&$S$&$k$&$S$\\\midrule
'''+ '\n'.join(tab)+r'''
\bottomrule
\end{tabular}
\end{table}
'''+f'''
O corte selecionado teve menor mediana em {S['ganhos_reservados']} das {S['total_celulas']} combinações reservadas. As razões variaram entre {fmt(S['speedup_min'])} e {fmt(S['speedup_max'])}; a média geométrica das {S['total_celulas']} razões foi {fmt(S['speedup_geometrico'])}. Essa agregação atribui o mesmo peso a cada combinação, não representa uma distribuição de uso real e não constitui garantia para outro computador. O corte escolhido no ajuste coincidiu nominalmente com o de menor mediana na avaliação em {agreements} combinações; nos demais casos, manteve-se a escolha original para evitar reutilizar a avaliação como ajuste.
'''+r'''
\begin{figure}[htbp]
\centering\includegraphics[width=\linewidth]{figuras/tempos.pdf}
\caption{Tempo mediano das médias por processo na avaliação. Faixas indicam mínimo e máximo entre os três processos. O corte selecionado pode mudar com $n$; H24 é uma configuração fixa.}
\label{fig:tempos}
\end{figure}
A Figura~\ref{fig:limiares} apresenta todas as opções em $n=1048576$. A comparação restringe-se ao conjunto testado: mesmo quando a melhor opção é o maior limiar disponível, não se conclui que aumentar $k$ indefinidamente continuaria reduzindo o tempo. Em pior caso, $k=n$ transforma a rotina em Insertion Sort quadrático.
\begin{figure}[htbp]
\centering\includegraphics[width=\linewidth]{figuras/limiares.pdf}
\caption{Speedup por limiar em $n=1048576$, usando a avaliação. Comparações entre H16/H24 e H32/H48 não separam algoritmos diferentes nesse tamanho.}
\label{fig:limiares}
\end{figure}

\subsection{Crescimento empírico e ajuste}
Para limiar fixo, a previsão de pior caso é $\Theta(n\log n)$. A Figura~\ref{fig:normalizado} divide os tempos por $n\log_2 n$ para tornar desvios visíveis. A razão não precisa ser constante em tamanhos finitos: termos de menor ordem, custos de chamadas, compilação JIT, estado da memória e frequência efetiva também influenciam o tempo.
\begin{figure}[htbp]
\centering\includegraphics[width=\linewidth]{figuras/normalizado.pdf}
\caption{Tempo normalizado por $n\log_2 n$ para PURO e H24. O tamanho não potência de dois pode alterar o tamanho efetivo das folhas.}
\label{fig:normalizado}
\end{figure}
A Tabela~\ref{tab:ajustes} fornece os coeficientes de H24 em microssegundos; os demais ajustes estão nos dados da análise. Coeficientes negativos são admissíveis no ajuste descritivo sobre esse intervalo e não representam custos físicos negativos. O erro quadrático médio (RMSE) é apresentado em milissegundos. Os resíduos da Figura~\ref{fig:residuos} mostram as divergências que o valor de $R^2$ sozinho pode ocultar.
\begin{table}[htbp]
\centering\small
\caption{Ajuste $t=a n\log_2n+b n+c$ para H24, com sete pontos.}
\label{tab:ajustes}
\begin{tabular}{lrrrrr}\toprule
Perfil&$a$ ($\mu$s)&$b$ ($\mu$s)&$c$ ($\mu$s)&$R^2$&RMSE (ms)\\\midrule
'''+ '\n'.join(fittable)+r'''
\bottomrule\end{tabular}
\end{table}
\begin{figure}[htbp]
\centering\includegraphics[width=\linewidth]{figuras/residuos.pdf}
\caption{Resíduos dos ajustes de PURO e H24: tempo observado menos ajustado. O ajuste é descritivo, sem extrapolação ou prova de complexidade.}
\label{fig:residuos}
\end{figure}

\subsection{Operações, memória e interpretação}
A Figura~\ref{fig:operacoes} compara contagens independentes da temporização. Cortes maiores diminuem a quantidade de intercalações, mas podem aumentar deslocamentos de inserção. Em entradas crescentes, a inserção não desloca chaves: seu custo por folha é linear. Em entradas decrescentes, cada chave pode deslocar o prefixo inteiro da folha, realizando o termo quadrático. A soma desses custos sobre as folhas explica o termo $nk$ do limite de pior caso.
\begin{figure}[htbp]
\centering\includegraphics[width=\linewidth]{figuras/operacoes.pdf}
\caption{Comparações e escritas médias em $n=1048576$. São dez instâncias nos perfis aleatório e quase ordenado e uma nos determinísticos. Essas contagens não participam da medição principal de tempo.}
\label{fig:operacoes}
\end{figure}
Nos tamanhos potência de dois, a identidade das folhas produz igualdade das contagens de H16/H24 e H32/H48; o tamanho adicional distingue os cortes. Logo, uma diferença de tempo entre esses pares nas potências de dois não demonstra vantagem do valor nominal do limiar. Essa observação também limita interpretações que tentariam transferir diretamente o corte 24 de \cite{R08} para outra implementação.

Para $n=1048576$, o conteúdo do buffer ocupa 4194304 bytes (4 MiB), e o vetor de entrada ocupa outros 4 MiB. Esse cálculo é compatível com espaço auxiliar $\Theta(n)$, acrescido da pilha logarítmica, e independe do heap de 1 GiB. As bases, referências e estruturas internas do JMH pertencem ao aparato de medição. Não foi realizada medição de memória residente exclusiva nem de faltas de cache.

\subsection{Ameaças à validade}
Os resultados se restringem a inteiros e dados sintéticos em um computador. Três processos fornecem poucas unidades independentes para inferência; as amplitudes publicadas e o controle PURO/H1 recomendam cautela diante de diferenças pequenas. As iterações curtas, aquecimento limitado, cópia por invocação, ordem fixa dentro dos blocos e execução tardia do tamanho adicional podem afetar as comparações. A atividade concorrente conhecida de preparação motivou as duas repetições documentadas, sem ocultar os dados originais; outras atividades do sistema, temperatura, frequência e pausas de GC não foram isoladas por instrumentação dedicada.

Além disso, escolher um corte por tamanho e perfil exige informação sobre a entrada e não produz automaticamente uma política de produção. Os perfis determinísticos repetem a mesma instância em ambas as fases. A seleção no ajuste pode favorecer flutuações; a avaliação reservada reduz essa reutilização para os perfis aleatório e quase ordenado, mas não elimina a variância de medição. Os ganhos não demonstram superioridade sobre TimSort, Powersort ou outros algoritmos que não foram implementados, nem causalidade de cache.

\section{Conclusão}
O estudo implementou e verificou Merge Sort convencional e híbrido, mantendo fixa a intercalação e variando o caso-base. A dedução de pior caso $\Theta(n\log(n/k)+nk)$ descreve o compromisso entre reduzir intercalações e aumentar inserções; para $k$ constante, permanece a ordem $\Theta(n\log n)$. A experimentação mostra como esse compromisso se manifesta no ambiente avaliado, com operações, tempos, dispersão e escolhas de limiar documentados.
'''+f'''
Na avaliação reservada, os cortes escolhidos no ajuste apresentaram menor mediana em {S['ganhos_reservados']} de {S['total_celulas']} combinações. Esse resultado é descritivo: o controle funcionalmente idêntico PURO/H1 também variou, e cortes nominais diferentes podem produzir exatamente as mesmas folhas. Não se estabelece um limiar universal, uma melhora significativa em todos os casos ou uma causa de hardware para os ganhos.
'''+r'''
Como continuidade, recomenda-se ampliar durações e processos, randomizar também as variantes, variar mais tamanhos não potência de dois, avaliar dados com duplicatas e tipos maiores e repetir o estudo em outros equipamentos. Uma medição específica de cache e GC permitiria investigar mecanismos hoje apenas plausíveis. Código, gerador, scripts, dados brutos e instruções de reprodução estão disponíveis no repositório público do projeto\footnote{\url{https://github.com/felipebrazao/mergesort-hibrido}.}.

\section*{Declaração de uso de ferramentas de IA}
Foi utilizado ChatGPT/Codex, da OpenAI, para apoio à busca e organização das referências, síntese assistida, redação, tradução, revisão, implementação, testes, scripts de experimentação e análise, preparação de gráficos e documentos. O grupo informou consulta às dez fontes e leitura integral de R08, R09 e R10. As medições publicadas foram produzidas pela execução dos programas no computador descrito; não foram inventados resultados experimentais. As ferramentas de IA não substituem a conferência das fontes e a responsabilidade dos autores pela revisão e defesa do trabalho.

\bibliographystyle{sbc}
\bibliography{referencias}
\end{document}
'''
prefix=base.split(r'\section{Metodologia prevista}')[0]
with (ROOT/'resultados/analise/operacoes-resumo.csv').open(encoding='utf-8') as f:oprows=list(csv.DictReader(f))
choice=index['decrescente',1048576]
oper=lambda v:next(r for r in oprows if r['perfil']=='decrescente' and int(r['n'])==1048576 and r['variante']==v)
pureops=oper('PURO');hybops=oper(choice['variante'])
concrete=(f"Em entrada decrescente com $n=1048576$, o corte selecionado $k={choice['k_ajuste']}$ realizou {fmt(float(hybops['comparacoes_media'])/1e6)} milhões de comparações e {fmt(float(hybops['movimentacoes_media'])/1e6)} milhões de escritas, contra {fmt(float(pureops['comparacoes_media'])/1e6)} e {fmt(float(pureops['movimentacoes_media'])/1e6)} milhões no convencional. A razão temporal reservada foi $S={fmt(choice['speedup'])}$. As contagens caracterizam o algoritmo, mas não formam, isoladamente, um modelo suficiente do tempo da JVM.\n\n")
results=results.replace(r'Para $n=1048576$, o conteúdo do buffer',concrete+r'Para $n=1048576$, o conteúdo do buffer')
final=prefix+methods+results
# Reescritas com lambdas mantêm escapes LaTeX; normalizar apenas delimitadores introduzidos acima.
final=final.replace('}\\n\\author','}\n\\author').replace('}\\nA combinação','}\nA combinação').replace('}\\nCombining','}\nCombining').replace('\\n\\end{resumo}','\n\\end{resumo}').replace('\\n\\end{abstract}','\n\\end{abstract}')
assert r'\section{Resultados e discussão}' in final
(ROOT/'artigo/artigo-final.tex').write_text(final,encoding='utf-8')
print('Artigo final preparado. Palavras dos resumos:',len(resumo.split()),len(abstract.split()))
