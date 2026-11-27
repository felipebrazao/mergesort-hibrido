"""Normaliza codificação/fins de linha sem alterar observações e preserva o ambiente inicial bruto."""
from pathlib import Path
import json,shutil
ROOT=Path(__file__).resolve().parents[1]
for path in (ROOT/'resultados').rglob('*.log'):
    data=path.read_bytes()
    if data.startswith((b'\xff\xfe',b'\xfe\xff')):path.write_text(data.decode('utf-16').replace('\r\n','\n'),encoding='utf-8',newline='\n')
# Os hashes publicados devem continuar válidos em clones Windows e Linux.
# Conservar a representação numérica emitida pelo JMH; mudar somente CRLF para LF.
for path in (ROOT/'resultados').rglob('*.json'):
    if path.name.startswith(('aleatorio-','crescente-','decrescente-','quase-')):
        path.write_bytes(path.read_bytes().replace(b'\r\n',b'\n'))
countfile=ROOT/'resultados/final/contagens.csv'
countfile.write_bytes(countfile.read_bytes().replace(b'\r\n',b'\n'))
envpath=ROOT/'resultados/final/ambiente.json'
backup=ROOT/'resultados/final/ambiente-inicial-bruto.json'
if not backup.exists():shutil.copy2(envpath,backup)
env=json.loads(backup.read_text(encoding='utf-8-sig'))
first=json.loads(next((ROOT/'resultados/final').glob('crescente-ajuste-1048576.json')).read_text(encoding='utf-8'))[0]
env['java']=f'{first["vmName"]} {first["vmVersion"]}; JDK {first["jdkVersion"]}'
env['normalizacao']='Versão Java normalizada dos metadados JMH; serialização original do PowerShell preservada em ambiente-inicial-bruto.json.'
provenance=ROOT/'resultados/final/proveniencia-codigo.json'
if provenance.exists():
    info=json.loads(provenance.read_text(encoding='utf-8-sig'))
    if info['jar_sha256']==env.get('jar_sha256'):env['revisao_codigo_medido']=info['revisao_fontes_java']
envpath.write_text(json.dumps(env,ensure_ascii=False,indent=2),encoding='utf-8')
print('Logs em UTF-8 e dados em LF; observações e representação numérica JMH preservadas.')
