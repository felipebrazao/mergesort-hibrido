"""Analisa somente resultados JMH reais e completos; gera tabelas e figuras reproduzíveis."""
from pathlib import Path
from collections import defaultdict
import csv, json, math, hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'resultados'/'analise'
OUT.mkdir(parents=True,exist_ok=True)
FIG=ROOT/'artigo'/'figuras'
FIG.mkdir(parents=True,exist_ok=True)
PROFILES=['aleatorio','crescente','decrescente','quase']
LABELS={'aleatorio':'Aleatório','crescente':'Crescente','decrescente':'Decrescente','quase':'Quase ordenado'}
NS=[1024,4096,16384,65536,262144,655360,1048576]
VS=['PURO','H1','H4','H8','H16','H24','H32','H48','H64']
COLORS={'PURO':'#234661','H24':'#b95625','selecionado':'#208779'}
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':140})

def csvout(name,rows):
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    configs={};iterations=[];forkrows=[];hashes=[]
    for p in PROFILES:
      for fase in ['ajuste','avaliacao']:
       for n in NS:
        path=ROOT/'resultados'/'final'/f'{p}-{fase}-{n}.json'
        data=json.loads(path.read_text(encoding='utf-8-sig'))
        assert len(data)==9,(path,'configurações incompletas')
        hashes.append({'arquivo':str(path.relative_to(ROOT)).replace('\\','/'),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
        for d in data:
            pars=d['params'];v=pars['variante'];assert v in VS
            assert pars['perfil']==p and pars['fase']==fase and int(pars['n'])==n
            assert d['primaryMetric']['scoreUnit']=='us/op'
            raw=np.asarray(d['primaryMetric']['rawData'],dtype=float)
            assert raw.shape==(3,10),(path,v,raw.shape)
            assert np.isfinite(raw).all() and (raw>0).all()
            means=raw.mean(axis=1);q1,med,q3=np.percentile(means,[25,50,75])
            key=(fase,p,n,v);assert key not in configs
            configs[key]={'fase':fase,'perfil':p,'n':n,'variante':v,'media_us':float(raw.mean()),'mediana_processos_us':float(med),'q1_processos_us':float(q1),'q3_processos_us':float(q3),'min_processo_us':float(means.min()),'max_processo_us':float(means.max()),'media_jmh_us':d['primaryMetric']['score'],'forks':3,'iteracoes_por_fork':10}
            for f,fork in enumerate(raw,1):
                forkrows.append({'fase':fase,'perfil':p,'n':n,'variante':v,'fork':f,'media_us':float(fork.mean()),'mediana_us':float(np.median(fork))})
                for it,t in enumerate(fork,1):
                    iterations.append({'fase':fase,'perfil':p,'n':n,'variante':v,'fork':f,'iteracao':it,'semente':(10000 if fase=='ajuste' else 20000)+it,'tempo_us':float(t)})
    assert len(configs)==504
    csvout('resumo-configuracoes.csv',list(configs.values()));csvout('medias-processos.csv',forkrows);csvout('iteracoes.csv',iterations)
    csvout('integridade-dados.csv',hashes)
    selected=[]
    for p in PROFILES:
      for n in NS:
        candidates=[(configs['ajuste',p,n,v]['mediana_processos_us'],int(v[1:]),v) for v in VS if v!='PURO']
        _,k,v=min(candidates)
        pure=configs['avaliacao',p,n,'PURO'];hyb=configs['avaliacao',p,n,v]
        eval_best=min((configs['avaliacao',p,n,z]['mediana_processos_us'],int(z[1:]),z) for z in VS if z!='PURO')[2]
        selected.append({'perfil':p,'n':n,'k_ajuste':k,'variante':v,'puro_us':pure['mediana_processos_us'],'hibrido_us':hyb['mediana_processos_us'],'speedup':pure['mediana_processos_us']/hyb['mediana_processos_us'],'k_melhor_avaliacao_descritivo':int(eval_best[1:]),'puro_min_us':pure['min_processo_us'],'puro_max_us':pure['max_processo_us'],'hibrido_min_us':hyb['min_processo_us'],'hibrido_max_us':hyb['max_processo_us']})
    csvout('limiares-reservados.csv',selected)
    fits=[];residuals=[]
    for p in PROFILES:
      for v in VS:
        x=np.asarray(NS,dtype=float);y=np.array([configs['avaliacao',p,n,v]['mediana_processos_us'] for n in NS])
        # Escala apenas para condicionamento numérico; coeficientes exportados nas unidades originais.
        X=np.column_stack((x*np.log2(x)/1e6,x/1e6,np.ones(len(x))))
        coef=np.linalg.lstsq(X,y,rcond=None)[0];pred=X@coef;res=y-pred
        sst=float(((y-y.mean())**2).sum());r2=1-float((res**2).sum())/sst if sst else None
        fits.append({'perfil':p,'variante':v,'a_us':float(coef[0]/1e6),'b_us':float(coef[1]/1e6),'c_us':float(coef[2]),'r2':r2,'rmse_us':float(np.sqrt(np.mean(res**2))),'pontos':7,'parametros':3})
        for n,obs,estim,erro in zip(NS,y,pred,res):residuals.append({'perfil':p,'variante':v,'n':n,'observado_us':float(obs),'ajustado_us':float(estim),'residuo_us':float(erro)})
    csvout('ajustes.csv',fits);csvout('residuos.csv',residuals)
    smap={(r['perfil'],r['n']):r for r in selected}
    fig,axs=plt.subplots(2,2,figsize=(8.5,6),layout='constrained')
    for ax,p in zip(axs.flat,PROFILES):
        for v,label in [('PURO','Convencional'),('H24','Híbrido k=24'),('selecionado','k escolhido no ajuste')]:
            rows=[configs['avaliacao',p,n,smap[p,n]['variante'] if v=='selecionado' else v] for n in NS]
            y=np.array([r['mediana_processos_us'] for r in rows])/1000
            low=np.array([r['min_processo_us'] for r in rows])/1000;high=np.array([r['max_processo_us'] for r in rows])/1000
            ax.plot(NS,y,{'PURO':'o-','H24':'s--','selecionado':'D:'}[v],label=label,color=COLORS[v],markersize=3)
            ax.fill_between(NS,low,high,alpha=.09,color=COLORS[v])
        ax.set(xscale='log',yscale='log',title=LABELS[p],xlabel='Tamanho n',ylabel='Tempo (ms)');ax.grid(alpha=.18)
    axs[0,0].legend(fontsize=11)
    savefig(fig,'tempos')
    fig,axs=plt.subplots(2,2,figsize=(8.5,5.6),layout='constrained')
    for ax,p in zip(axs.flat,PROFILES):
        for v in ['PURO','H24']:
            x=np.asarray(NS);y=np.array([configs['avaliacao',p,n,v]['mediana_processos_us'] for n in NS]);ax.plot(x,y/(x*np.log2(x)),'o-' if v=='PURO' else 's--',color=COLORS[v],label=v)
        ax.set(xscale='log',title=LABELS[p],xlabel='Tamanho n',ylabel='t / (n log₂ n) [µs]');ax.grid(alpha=.18)
    axs[0,0].legend();savefig(fig,'normalizado')
    fig,axs=plt.subplots(2,2,figsize=(8.5,5.6),layout='constrained')
    for ax,p in zip(axs.flat,PROFILES):
        for v in ['PURO','H24']:
            rs=[r for r in residuals if r['perfil']==p and r['variante']==v];ax.plot(NS,[r['residuo_us']/1000 for r in rs],'o-' if v=='PURO' else 's--',color=COLORS[v],label=v)
        ax.axhline(0,color='#777777',linewidth=.7);ax.set(xscale='log',title=LABELS[p],xlabel='Tamanho n',ylabel='Resíduo (ms)');ax.grid(alpha=.18)
    axs[0,0].legend();savefig(fig,'residuos')
    ks=[1,4,8,16,24,32,48,64]
    matrix=np.array([[configs['avaliacao',p,1048576,'PURO']['mediana_processos_us']/configs['avaliacao',p,1048576,'H'+str(k)]['mediana_processos_us'] for k in ks] for p in PROFILES])
    fig,ax=plt.subplots(figsize=(8.5,2.8),layout='constrained');im=ax.imshow(matrix,cmap='YlGnBu',aspect='auto');ax.set_xticks(range(8),ks);ax.set_yticks(range(4),[LABELS[p] for p in PROFILES]);ax.set_xlabel('Limiar k; n = 1.048.576')
    for i in range(4):
      for j in range(8):ax.text(j,i,f'{matrix[i,j]:.2f}×',ha='center',va='center',color='white' if matrix[i,j]>(matrix.min()+matrix.max())/2 else '#152d3e',fontsize=11)
    fig.colorbar(im,ax=ax,label='Speedup sobre o convencional');savefig(fig,'limiares')
    with (ROOT/'resultados/final/contagens.csv').open(encoding='utf-8') as f:counts=list(csv.DictReader(f))
    expected=2*7*9*(10+1+1+10);assert len(counts)==expected,(len(counts),expected)
    count_keys=set()
    for r in counts:
        key=(r['fase'],r['perfil'],int(r['n']),r['variante'],int(r['semente']))
        assert key not in count_keys,('contagem duplicada',key)
        count_keys.add(key)
        assert r['fase'] in ['ajuste','avaliacao'] and r['perfil'] in PROFILES and int(r['n']) in NS and r['variante'] in VS
        assert int(r['comparacoes'])>=0 and int(r['movimentacoes'])>=0 and int(r['buffer_bytes'])==4*int(r['n'])
    # Verificação independente por fórmulas exatas, não por uma segunda cópia do código.
    analytic_checks=0
    for r in counts:
        n=int(r['n']);v=r['variante'];k=1 if v=='PURO' else int(v[1:])
        if n & (n-1):continue
        m=2**(k.bit_length()-1);levels=(n//m).bit_length()-1
        if k==1:
            assert int(r['movimentacoes'])==2*n*levels
            assert (n//2)*levels<=int(r['comparacoes'])<=n*levels-n+1
            analytic_checks+=1
        if r['perfil'] in ['crescente','decrescente']:
            insercoes=n-n//m if r['perfil']=='crescente' else n*(m-1)//2
            comparisons=insercoes+(n//2)*levels
            moves=(n-n//m if r['perfil']=='crescente' else n*(m-1)//2+n-n//m)+2*n*levels
            assert int(r['comparacoes'])==comparisons,(r,'comparações teóricas',comparisons)
            assert int(r['movimentacoes'])==moves,(r,'escritas teóricas',moves)
            analytic_checks+=1
    (OUT/'verificacao-analitica.json').write_text(json.dumps({'verificacoes_exatas_e_limites':analytic_checks,'todas_passaram':True},indent=2),encoding='utf-8')
    op_summary=[]
    for p in PROFILES:
      for n in NS:
       for v in VS:
        group=[r for r in counts if r['fase']=='avaliacao' and r['perfil']==p and int(r['n'])==n and r['variante']==v]
        number=1 if p in ['crescente','decrescente'] else 10
        assert len(group)==number and {int(r['semente']) for r in group}==set(range(20001,20001+number))
        op_summary.append({'perfil':p,'n':n,'variante':v,'comparacoes_media':float(np.mean([int(r['comparacoes']) for r in group])),'movimentacoes_media':float(np.mean([int(r['movimentacoes']) for r in group])),'buffer_bytes':4*n,'instancias_distintas':len(group)})
    csvout('operacoes-resumo.csv',op_summary)
    for p in PROFILES:
      for n in NS:
        aa=[r for r in op_summary if r['perfil']==p and r['n']==n and r['variante'] in ['PURO','H1']]
        assert aa[0]['comparacoes_media']==aa[1]['comparacoes_media'] and aa[0]['movimentacoes_media']==aa[1]['movimentacoes_media']
        if n!=655360:
            for pair in [('H16','H24'),('H32','H48')]:
                bb=[r for r in op_summary if r['perfil']==p and r['n']==n and r['variante'] in pair]
                assert bb[0]['comparacoes_media']==bb[1]['comparacoes_media'] and bb[0]['movimentacoes_media']==bb[1]['movimentacoes_media']
    fig,axs=plt.subplots(1,2,figsize=(8.5,3.1),layout='constrained')
    for ax,metric,label in zip(axs,['comparacoes_media','movimentacoes_media'],['Comparações (milhões)','Escritas (milhões)']):
        for p in PROFILES:
            rows=[next(r for r in op_summary if r['perfil']==p and r['n']==1048576 and r['variante']=='H'+str(k)) for k in ks]
            ax.plot(ks,[r[metric]/1e6 for r in rows],'o-',label=LABELS[p],markersize=3)
        ax.set(xlabel='Limiar k',ylabel=label);ax.grid(alpha=.18)
    axs[0].legend(fontsize=11);savefig(fig,'operacoes')
    speedups=[r['speedup'] for r in selected]
    summary={'configuracoes':len(configs),'processos_jvm':len(forkrows),'iteracoes_medidas':len(iterations),'instancias_contadas':len(counts),'ganhos_reservados':sum(s>1 for s in speedups),'total_celulas':28,'speedup_min':min(speedups),'speedup_max':max(speedups),'speedup_geometrico':math.exp(float(np.log(speedups).mean())),'escolhas':selected,'ajustes':[r for r in fits if r['variante'] in ['PURO','H24']],'h1_speedup_min':min(configs['avaliacao',p,n,'PURO']['mediana_processos_us']/configs['avaliacao',p,n,'H1']['mediana_processos_us'] for p in PROFILES for n in NS),'h1_speedup_max':max(configs['avaliacao',p,n,'PURO']['mediana_processos_us']/configs['avaliacao',p,n,'H1']['mediana_processos_us'] for p in PROFILES for n in NS)}
    (OUT/'sintese.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in summary.items() if k not in ['escolhas','ajustes']},ensure_ascii=False,indent=2))

def savefig(fig,name):
    fig.savefig(FIG/(name+'.pdf'));fig.savefig(FIG/(name+'.png'),dpi=180);plt.close(fig)

if __name__=='__main__':main()
