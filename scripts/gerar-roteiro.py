from pathlib import Path
import json
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,KeepTogether,PageBreak
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'entrega/segundo-bimestre';OUT.mkdir(parents=True,exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold','C:/Windows/Fonts/arialbd.ttf'))
styles=getSampleStyleSheet();navy=colors.HexColor('#193d50')
styles.add(ParagraphStyle(name='TituloRoteiro',fontName='Arial-Bold',fontSize=19,leading=23,textColor=navy,spaceAfter=14))
styles.add(ParagraphStyle(name='SecaoRoteiro',fontName='Arial-Bold',fontSize=12,leading=16,textColor=navy,spaceBefore=12,spaceAfter=6,keepWithNext=True))
styles.add(ParagraphStyle(name='TextoRoteiro',fontName='Arial',fontSize=10.2,leading=14.5,spaceAfter=9))
styles.add(ParagraphStyle(name='MetaRoteiro',fontName='Arial',fontSize=9.1,leading=13,textColor=colors.HexColor('#516574'),spaceAfter=7))
P=lambda text,style='TextoRoteiro':Paragraph(escape(str(text)).replace('\n','<br/>'),styles[style])
notes=json.loads((ROOT/'documentacao/roteiro-seminario.json').read_text(encoding='utf-8'))
story=[P('Roteiro do seminário final','TituloRoteiro'),P('Merge Sort híbrido com Insertion Sort • Análise e Projeto de Algoritmos • CESUPA'),P('Duração planejada: 15 minutos. Os tempos abaixo são uma distribuição para ensaio; não comprovam a duração de uma apresentação realizada. As notas também estão no PowerPoint editável.'),Spacer(1,8)]
current=0
for n in notes:
    start=f'{current//60:02d}:{current%60:02d}';current+=n['segundos'];end=f'{current//60:02d}:{current%60:02d}'
    story+=[P(f'Slide {n["slide"]} — {n["titulo"]}','SecaoRoteiro'),P(f'{start}–{end} • {n["integrante"]}','MetaRoteiro'),P(n['roteiro'])]
assert current==900
story+=[PageBreak(),P('Preparação para a defesa','TituloRoteiro')]
qa=[
('O que foi isolado na comparação?','Somente o caso-base da mesma implementação de Merge Sort. Intercalação, buffer, entradas e ambiente são comuns. Não usamos otimizações extras apenas no híbrido, como detectar runs ou ignorar intercalações.'),
('Por que comparar PURO e H1?','As duas configurações executam exatamente o mesmo código com k=1. Suas contagens são iguais, mas seus tempos podem variar. Esse controle mostra a variabilidade de medição e impede apresentar toda diferença pequena como ganho do algoritmo.'),
('Como surge Θ(n log(n/k) + nk)?','A divisão equilibrada produz Θ(n/k) folhas com tamanho Θ(k). No pior caso, inserção em cada folha custa Θ(k²), somando Θ(nk). Os níveis de intercalação custam Θ(n) cada, em Θ(log(n/k)) níveis. Para k constante, permanece Θ(n log n).'),
('A teoria fornece um k ótimo universal?','Não. O limite assintótico omite constantes e não caracteriza uma JVM e uma máquina específicas. Selecionamos a menor mediana dentro de um conjunto finito de candidatos, para cada tamanho e perfil, e avaliamos essa escolha em sementes reservadas.'),
('Por que incluir 655.360?','Em potências de dois, as divisões geram comprimentos também potência de dois. Assim, cortes 16 e 24 param nas mesmas folhas de 16; cortes 32 e 48, nas mesmas folhas de 32. O tamanho 655.360 permite folhas de 20 e 40 e distingue esses pares. A extensão foi registrada antes de ser medida.'),
('Dez repetições significam dez processos independentes?','Não. Foram dez iterações medidas em cada um dos três processos. Cada iteração usa uma semente, e a sequência se repete nos processos. A análise calcula médias por processo e a mediana dessas três médias. Crescente e decrescente repetem a mesma instância determinística.'),
('Como evitar medir um vetor já ordenado?','Antes de cada chamada, o vetor de trabalho é restaurado por cópia de uma base não modificada. Essa cópia fica no setup por invocação, fora do método medido. O efeito da restauração sobre cache e o custo da temporização são reconhecidos como limitações.'),
('Por que contagens e tempo podem divergir?','Contagens registram apenas comparações de chaves e escritas em vetor/buffer. O tempo também depende da implementação compilada, chamadas, estado da memória, frequência e outras condições. Não foram medidos contadores de cache nem pausas de GC por perfilador dedicado; não identificamos essas hipóteses como causas comprovadas.'),
('Como a estabilidade foi verificada?','Inteiros iguais não revelam sua ordem original. Uma versão de observação transporta identidades pelas mesmas regras de deslocamento e intercalação, e os testes conferem a ordem original entre chaves iguais. A justificativa formal usa deslocamento apenas de chaves maiores e preferência pela esquerda em empates.'),
('Por que não usar Arrays.sort como competidor principal?','Arrays.sort é a referência de corretude. O objetivo experimental é isolar a mudança do caso-base do Merge Sort; uma biblioteca pode usar outro algoritmo e outras otimizações, impedindo atribuir o resultado somente ao limiar.'),
('O heap de 1 GiB é a memória do algoritmo?','Não. O buffer de inteiros exige 4n bytes de conteúdo; para n=1.048.576 são 4 MiB. Há também o vetor de entrada, cabeçalhos, pilha e estruturas do benchmark. A reserva da JVM não mede memória exclusiva da ordenação.'),
('Um R² alto demonstra Θ(n log n)?','Não. A complexidade é justificada pela análise formal. O ajuste empírico descreve sete tamanhos com três parâmetros e publica resíduos. Não é prova assintótica, não sustenta extrapolação automática e pode esconder diferenças importantes se observado isoladamente.'),
('Por que usar iterações de 200 ms?','O planejamento parcial previa um segundo. A duração foi reduzida e registrada antes da coleta final para viabilizar a entrega, mantendo dez medidas e três processos por configuração. Essa opção limita estabilização e precisão; uma continuação deve ampliar durações e verificar o comportamento ao longo do aquecimento.'),
('Por que houve uma segunda campanha?','Na campanha principal, k=64, o maior corte testado, venceu na maioria dos casos; uma vitória na borda não localiza o ótimo. A campanha complementar mediu PURO e H32 a H512 com o mesmo protocolo e máquina. Os speedups usam o PURO da própria campanha, sem comparar tempos absolutos. Ela localizou mínimos internos no aleatório, mas o crescente e a maior parte do quase ordenado seguiram na borda superior.'),
('Quais resultados podem ser defendidos?','Os valores efetivamente medidos, as contagens verificadas, a seleção reservada e a análise formal da implementação. Não afirmar que o híbrido vence todo algoritmo, que um k é universalmente ótimo, que houve significância estatística em todas as diferenças ou que cache foi a causa dos ganhos.')
]
for q,a in qa:story.extend([P(q,'SecaoRoteiro'),P(a)])
def footer(c,d):
    c.setFont('Arial',8);c.setFillColor(navy);c.drawString(42,24,'CESUPA • Merge Sort híbrido • Seminário final');c.drawRightString(A4[0]-42,24,str(d.page))
SimpleDocTemplate(str(OUT/'roteiro-seminario.pdf'),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=38,bottomMargin=40,title='Roteiro do seminário final — Merge Sort híbrido').build(story,onFirstPage=footer,onLaterPages=footer)
print('Roteiro PDF preparado; duração total:',current,'segundos')
