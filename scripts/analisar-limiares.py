"""Analisa exclusivamente a extensão; nunca escreve nas pastas da campanha principal."""
from pathlib import Path
from functools import lru_cache
import csv, hashlib, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'resultados/complementar-limiares'
OUT=BASE/'analise'
NS=[1024,4096,16384,65536,262144,655360,1048576]
PROFILES=['aleatorio','crescente','decrescente','quase']
LABELS=dict(zip(PROFILES,['Aleatório','Crescente','Decrescente','Quase ordenado']))
VS=['PURO','H32','H64','H128','H256','H512']
KS=[32,64,128,256,512]

def writecsv(name,rows):
    with (OUT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

@lru_cache(None)
def esperado(n,k,desc):
    if n<=k:
        inv=n*(n-1)//2 if desc else n-1
        return inv,inv+n-1 if desc else n-1
    a,b=n//2,n-n//2
    ca,ma=esperado(a,k,desc);cb,mb=esperado(b,k,desc)
    return ca+cb+(b if desc else a),ma+mb+2*n

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    configs={};forks=[];iterations=[];hashes=[]
    for p in PROFILES:
      for fase in ['ajuste','avaliacao']:
       for n in NS:
        path=BASE/f'{p}-{fase}-{n}.json'
        data=json.loads(path.read_text(encoding='utf-8-sig'))
        assert len(data)==6,(path,len(data))
        assert {d['params']['variante'] for d in data}==set(VS)
        hashes.append({'arquivo':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
        for d in data:
            pars=d['params'];v=pars['variante']
            assert (pars['perfil'],pars['fase'],int(pars['n']))==(p,fase,n)
            assert d['primaryMetric']['scoreUnit']=='us/op'
            assert d['forks']==3 and d['warmupIterations']==5 and d['measurementIterations']==10
            assert d['threads']==1
            assert d['warmupTime']=='200 ms' and d['measurementTime']=='200 ms'
            assert all(x in d['jvmArgs'] for x in ['-Xms1g','-Xmx1g','-XX:+UseG1GC'])
            raw=np.asarray(d['primaryMetric']['rawData'],dtype=float)
            assert raw.shape==(3,10) and np.isfinite(raw).all() and (raw>0).all()
            means=raw.mean(axis=1);q1,med,q3=np.percentile(means,[25,50,75])
            key=(fase,p,n,v);assert key not in configs
            configs[key]={'fase':fase,'perfil':p,'n':n,'variante':v,'mediana_processos_us':float(med),'min_processo_us':float(means.min()),'q1_processos_us':float(q1),'q3_processos_us':float(q3),'max_processo_us':float(means.max())}
            for f,values in enumerate(raw,1):
                forks.append({'fase':fase,'perfil':p,'n':n,'variante':v,'fork':f,'media_us':float(values.mean())})
                for i,t in enumerate(values,1):iterations.append({'fase':fase,'perfil':p,'n':n,'variante':v,'fork':f,'iteracao':i,'semente':(10000 if fase=='ajuste' else 20000)+i,'tempo_us':float(t)})
    assert len(configs)==336 and len(forks)==1008 and len(iterations)==10080
    speedups=[];selected=[]
    for fase in ['ajuste','avaliacao']:
     for p in PROFILES:
      for n in NS:
       pure=configs[fase,p,n,'PURO']['mediana_processos_us']
       bridge=configs[fase,p,n,'H64']['mediana_processos_us']
       for v in VS:
        row=configs[fase,p,n,v]
        speedups.append({**row,'speedup_puro':pure/row['mediana_processos_us'],'speedup_h64':bridge/row['mediana_processos_us']})
    for p in PROFILES:
     for n in NS:
      k=min(KS,key=lambda k:(configs['ajuste',p,n,'H'+str(k)]['mediana_processos_us'],k))
      ke=min(KS,key=lambda k:(configs['avaliacao',p,n,'H'+str(k)]['mediana_processos_us'],k))
      val=configs['avaliacao',p,n,'H'+str(k)]
      selected.append({'perfil':p,'n':n,'k_ajuste':k,'posicao_ajuste':'borda_inferior' if k==32 else 'borda_superior' if k==512 else 'interno','k_avaliacao_descritivo':ke,'posicao_avaliacao':'borda_inferior' if ke==32 else 'borda_superior' if ke==512 else 'interno','speedup_avaliacao':configs['avaliacao',p,n,'PURO']['mediana_processos_us']/val['mediana_processos_us'],'speedup_h64_avaliacao':configs['avaliacao',p,n,'H64']['mediana_processos_us']/val['mediana_processos_us']})
    countpath=BASE/'contagens.csv'
    with countpath.open(encoding='utf-8-sig',newline='') as f:counts=list(csv.DictReader(f))
    assert len(counts)==1848,len(counts)
    seen=set();groups={}
    for r in counts:
        fase,p,v=r['fase'],r['perfil'],r['variante'];n=int(r['n']);seed=int(r['semente'])
        assert fase in ['ajuste','avaliacao'] and p in PROFILES and v in VS and n in NS
        seeds=range(10001 if fase=='ajuste' else 20001,10011 if fase=='ajuste' else 20011)
        assert seed in seeds and (p not in ['crescente','decrescente'] or seed==seeds.start)
        key=fase,p,n,v,seed;assert key not in seen;seen.add(key)
        c,m=int(r['comparacoes']),int(r['movimentacoes']);assert int(r['buffer_bytes'])==4*n
        if p in ['crescente','decrescente']:assert (c,m)==esperado(n,1 if v=='PURO' else int(v[1:]),p=='decrescente'),r
        groups.setdefault((fase,p,n,v),[]).append((c,m))
    assert len(groups)==336
    # Continuidade funcional das referências comuns; não compara tempos entre campanhas.
    with (ROOT/'resultados/final/contagens.csv').open(encoding='utf-8-sig',newline='') as f:
        anteriores={(r['fase'],r['perfil'],int(r['n']),r['variante'],int(r['semente'])):(int(r['comparacoes']),int(r['movimentacoes'])) for r in csv.DictReader(f)}
    ponte=0
    for r in counts:
        if r['variante'] in ['PURO','H32','H64']:
            key=r['fase'],r['perfil'],int(r['n']),r['variante'],int(r['semente'])
            assert anteriores[key]==(int(r['comparacoes']),int(r['movimentacoes'])),key
            ponte+=1
    assert ponte==924,ponte
    ops=[]
    for (fase,p,n,v),values in groups.items():
        assert len(values)==(1 if p in ['crescente','decrescente'] else 10)
        ops.append({'fase':fase,'perfil':p,'n':n,'variante':v,'instancias':len(values),'comparacoes_media':float(np.mean([x[0] for x in values])),'escritas_media':float(np.mean([x[1] for x in values]))})
    hashes.append({'arquivo':countpath.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(countpath.read_bytes()).hexdigest()})
    for name,rows in [('resumo-configuracoes.csv',list(configs.values())),('medias-processos.csv',forks),('iteracoes.csv',iterations),('speedup-por-limiar.csv',speedups),('limiares-reservados.csv',selected),('operacoes-resumo.csv',ops),('integridade-dados.csv',hashes)]:writecsv(name,rows)
    plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
    fig,axs=plt.subplots(2,2,figsize=(8.5,5),layout='constrained')
    fig.suptitle('Campanha complementar — n = 1.048.576',fontsize=13)
    for ax,p in zip(axs.flat,PROFILES):
        for fase,style,label,color in [('ajuste','o--','Ajuste','#234661'),('avaliacao','s-','Avaliação','#b95625')]:
            ys=[configs[fase,p,1048576,'PURO']['mediana_processos_us']/configs[fase,p,1048576,'H'+str(k)]['mediana_processos_us'] for k in KS]
            ax.plot(KS,ys,style,label=label,color=color,markersize=4)
        ax.axhline(1,color='gray',lw=.7);ax.set_xscale('log',base=2);ax.set_xticks(KS,[str(k) for k in KS])
        ax.set(title=LABELS[p],xlabel='Limiar k',ylabel='Speedup sobre PURO');ax.grid(alpha=.2)
    axs[0,0].legend(fontsize=10)
    fig.savefig(OUT/'speedup-limiares.pdf');fig.savefig(OUT/'speedup-limiares.png',dpi=180);plt.close(fig)
    summary={'configuracoes':336,'processos_jvm':1008,'iteracoes_medidas':10080,'instancias_contadas':1848,'selecoes':selected,'por_perfil':{p:{'internos_ajuste':sum(r['posicao_ajuste']=='interno' for r in selected if r['perfil']==p),'internos_avaliacao':sum(r['posicao_avaliacao']=='interno' for r in selected if r['perfil']==p),'k_ajuste':[r['k_ajuste'] for r in selected if r['perfil']==p],'k_avaliacao':[r['k_avaliacao_descritivo'] for r in selected if r['perfil']==p]} for p in PROFILES}}
    (OUT/'sintese.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in summary.items() if k!='selecoes'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
