"""Exporta os dados da matriz corrigida para fichas legíveis, sem recontar R04 como revisado."""
from pathlib import Path
from xml.sax.saxutils import escape
import re
from openpyxl import load_workbook
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader,PdfWriter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'entrega/primeiro-bimestre'
w=load_workbook(DIR/'matriz-referencias.xlsx',data_only=True)
s=w['Matriz Analítica'];cross=w['Cruzamento']
styles=getSampleStyleSheet()
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold','C:/Windows/Fonts/arialbd.ttf'))
navy=colors.HexColor('#193d50');light=colors.HexColor('#eaf1f5');rule=colors.HexColor('#c9d7df')
styles.add(ParagraphStyle(name='TituloMatriz',fontName='Arial-Bold',fontSize=20,leading=24,textColor=navy,spaceAfter=14))
styles.add(ParagraphStyle(name='SecaoMatriz',fontName='Arial-Bold',fontSize=13,leading=16,textColor=navy,spaceBefore=10,spaceAfter=9))
styles.add(ParagraphStyle(name='TextoMatriz',fontName='Arial',fontSize=9.1,leading=12,spaceAfter=6))
styles.add(ParagraphStyle(name='CelulaMatriz',fontName='Arial',fontSize=8.1,leading=10.3,wordWrap='LTR',splitLongWords=True))
styles.add(ParagraphStyle(name='FonteMatriz',fontName='Arial',fontSize=8,leading=10.2,textColor=navy,spaceAfter=6,splitLongWords=True))
P=lambda text,sty='TextoMatriz':Paragraph(escape(str(text or '')).replace('\n','<br/>'),styles[sty])
story=[]
def table(data,widths,header=False):
    t=Table([[P(c,'CelulaMatriz') for c in row] for row in data],colWidths=widths,hAlign='LEFT')
    cmds=[('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.45,rule),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('BACKGROUND',(0,0),(0,-1),light)]
    if header:cmds.append(('BACKGROUND',(0,0),(-1,0),light))
    t.setStyle(TableStyle(cmds));return t
story+=[P('Matriz de referências','TituloMatriz'),P('Merge Sort com Insertion Sort','SecaoMatriz'),P('Primeiro bimestre • Matriz com referências no padrão SBC e contagem corrigida'),P(w['Instruções']['C31'].value),P('E4 — Divisão e conquista (principal); E1 — Complexidade (secundário).'),P('Pergunta de pesquisa','SecaoMatriz'),P('Como o limiar de troca para Insertion Sort afeta o desempenho do Merge Sort híbrido em entradas de diferentes tamanhos e graus de ordenação?'),P('Situação do acervo','SecaoMatriz')]
story.append(table([['Critério','Situação'],['Referências','10'],['Artigos de pesquisa revisados por pares','6: R05–R10; R04 não é necessário para a cota'],['Publicações recentes','3: R02 (2022), R09 e R10 (2023)'],['Livros','3: R01–R03'],['Trabalho clássico','R04: Knuth (1976), indicado no enunciado'],['Leituras integrais informadas','3: R08, R09 e R10'],['Demais leituras','Parciais, conforme informação registrada pelo grupo']],[180,343],True))
story+=[Spacer(1,10),P('As fichas seguintes reproduzem os quinze campos da matriz analítica. O cruzamento de conceitos e a análise da lacuna aparecem ao final. A linha de exemplo do professor permanece no XLSX e não compõe o acervo do grupo.'),P('Qualificação conforme consulta registrada em 11/10/2026: CAPES 2021–2024/Computação (R05 A2, R10 A1) e ICORE 2026 (R07–R09 A). R04/R06 não localizados nos recortes consultados; livros: não se aplica. Fontes e limites constam da documentação do projeto.'),PageBreak()]
notes=(ROOT/'documentacao/notas-matriz.md').read_text(encoding='utf-8')
labels=['ID','Referência completa (SBC)','Tipo','Veículo','Ano','Qualificação','Eixo da ementa','Problema abordado (entrada → saída)','Paradigma / técnica','Complexidade / garantia','Tipo de validação','Principais resultados','Limitações e lacunas','Uso no nosso artigo','Nível de leitura']
for row in range(3,13):
    vals=[s.cell(row,c).value for c in range(1,16)];rid=vals[0]
    heading=re.search(r'## '+rid+r' — (.*)',notes).group(1)
    story.append(P(rid+' — '+heading,'SecaoMatriz'));story.append(table(list(zip(labels,vals)),[143,380]))
    section=re.search(r'## '+rid+r' — .*?\n(.*?)(?=\n## |\Z)',notes,re.S).group(1).strip()
    summary=section.split('\n\n')[0];story+=[Spacer(1,9),P('Rastreabilidade: '+summary)]
    links=re.findall(r'\[Fonte \d+\]\((.*?)\)',section)
    for i,url in enumerate(links,1):story.append(P(f'Fonte de apoio {i}: {url}','FonteMatriz'))
    story.append(PageBreak())
story+=[P('Cruzamento: conceito × referência','TituloMatriz'),P('X indica cobertura substantiva no escopo consultado. Célula vazia indica conceito não identificado nesse escopo, sem implicar leitura aprofundada de todas as fontes.')]
data=[['ID']+['C'+str(i) for i in range(1,9)]]
for r in range(5,15):data.append([cross.cell(r,1).value]+[cross.cell(r,c).value or '' for c in range(3,11)])
data.append(['Total']+[sum(1 for r in range(5,15) if cross.cell(r,c).value=='X') for c in range(3,11)])
story.append(table(data,[55]+[58.5]*8,True));story.append(Spacer(1,10))
for i,c in enumerate(range(3,11),1):story.append(P(f'C{i} — {cross.cell(4,c).value}'))
story+=[P('Critério de marcação','SecaoMatriz'),P('C4 inclui rotinas para sequências pequenas: R10 aborda essa parte do conceito, sem ser estudo de Insertion Sort. C5 inclui cortes ou extensões mínimas de runs efetivamente discutidos, sem exigir otimização sistemática de k. C7 exige discussão substantiva de memória/cache, não apenas menção ao espaço auxiliar.'),P('Análise da lacuna','SecaoMatriz'),P(cross['A28'].value),PageBreak()]
story+=[P('Delimitação para o artigo parcial','TituloMatriz')]
for title,text in [
('Comparação principal','Implementar Merge Sort convencional e a mesma implementação com Insertion Sort quando o comprimento do subvetor for menor ou igual a k. Manter o método de intercalação entre as variantes.'),
('Isolamento do efeito','Não usar outras otimizações somente no híbrido. Teste de metades já ordenadas, alternância de buffers e outras melhorias devem ficar fora da comparação principal ou ser avaliados separadamente.'),
('Entradas e limiares','Proposta do primeiro bimestre: entradas aleatórias, crescentes, decrescentes e quase ordenadas por trocas com semente documentada. Testar k em {1, 4, 8, 16, 24, 32, 48, 64}. São escolhas propostas pelo grupo, não resultados das fontes.'),
('Ambiente previsto','Computador pessoal: AMD Ryzen 5 7520U, 8 GB de RAM, x64 e Windows 11 Home Single Language. Usar Java 21, JMH, uma thread de benchmark, aquecimento e heap de 1 GiB. Reconfirmar as configurações antes dos experimentos.'),
('Experimentos previstos','Adotar pelo menos cinco tamanhos crescentes e dez repetições medidas por configuração. Gerar/copiar entradas fora do intervalo cronometrado; comparar os algoritmos nas mesmas instâncias e documentar o ambiente e a dispersão dos tempos.'),
('Métricas','Medir tempo e sua dispersão. Contar comparações e movimentações em execuções separadas das medições principais de tempo. Verificar ordenação, preservação dos elementos e estabilidade, se declarada.'),
('Interpretação','Confrontar as curvas com n log n e apresentar speedup como tempo do Merge Sort convencional dividido pelo tempo do híbrido. Selecionar limiar num conjunto de ajuste e avaliar em instâncias independentes. Não atribuir diferenças a cache sem contadores específicos.'),
('Análise do grupo','Para 1 ≤ k ≤ n, divisão balanceada, inserção quadrática no pior caso e intercalação linear em cada nível produzem Θ(n log(n/k) + nk). Para k constante, permanece Θ(n log n). Esta é uma dedução para a variante proposta, e não um teorema atribuído a R08 ou R09.')]:story+=[P(title,'SecaoMatriz'),P(text)]

def footer(c,doc):
    c.setFont('Arial',8);c.setFillColor(navy);c.drawString(36,24,'Ordenação híbrida • Matriz de referências • Padrão SBC');c.drawRightString(A4[0]-36,24,str(doc.page))
path=DIR/'matriz-referencias.pdf'
SimpleDocTemplate(str(path),pagesize=A4,rightMargin=36,leftMargin=36,topMargin=34,bottomMargin=42,title='Matriz de referências — Merge Sort híbrido',author='Grupo CESUPA').build(story,onFirstPage=footer,onLaterPages=footer)
writer=PdfWriter();writer.append(DIR/'artigo-parcial.pdf');writer.append(path)
with (DIR/'artigo-com-anexo.pdf').open('wb') as f:writer.write(f)
print('Matriz:',len(PdfReader(path).pages),'páginas; artigo com anexo:',len(PdfReader(DIR/'artigo-com-anexo.pdf').pages))
