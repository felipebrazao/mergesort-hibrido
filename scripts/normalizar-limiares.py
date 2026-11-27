"""Normaliza somente a pasta complementar, preservando valores medidos."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'resultados/complementar-limiares'

def conferir_principal():
    manifest=json.loads((BASE/'preservacao-principal.json').read_text(encoding='utf-8'))
    actual={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['final','analise'] for p in (ROOT/'resultados'/folder).rglob('*') if p.is_file()}
    published=BASE/'preservacao-principal-git.json'
    canonical=json.loads(published.read_text(encoding='utf-8')) if published.exists() else manifest
    assert actual==manifest or actual==canonical,'A campanha principal não corresponde a nenhum snapshot registrado.'
    print('Campanha principal preservada:',len(actual),'arquivos byte a byte.')

def main():
    conferir_principal()
    for p in BASE.rglob('*'):
        if not p.is_file() or p.suffix not in ['.json','.csv','.log']:continue
        raw=p.read_bytes()
        encoding='utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig'
        text=raw.decode(encoding).replace('\r\n','\n')
        p.write_bytes(text.encode('utf-8'))
    conferir_principal()
    print('Somente codificação e finais de linha normalizados; valores numéricos preservados.')

if __name__=='__main__':main()
