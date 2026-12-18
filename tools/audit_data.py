"""Audit S22 Data without converting or publishing client assets."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter, defaultdict

import mu_crypto as mu
from local_bmd import ROOT, LOCAL, DATA, PRIVATE
from build_scenes import read_camera_config

OUT = ROOT/'docs'/'bmd'
SOURCE = LOCAL.parent


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def model(b):
    meshes,bones,actions = struct.unpack_from('<3H',b,36)
    off,triangles,vertices,frames = 42,0,0,0
    textures = []
    for _ in range(meshes):
        v,n,t,f,_ = struct.unpack_from('<5h',b,off)
        check(min(v,n,t,f)>=0,'Contagem negativa')
        triangles += f
        vertices += v
        off += 10 + v*16 + n*20 + t*8 + f*64
        check(off+32<=len(b),'Malha incompleta')
        textures.append(b[off:off+32].split(b'\0')[0].decode('cp949','replace'))
        off += 32
    for _ in range(actions):
        count,lock = struct.unpack_from('<hB',b,off)
        check(count>=0,'Animação com tamanho negativo')
        frames += count
        off += 3+(count*12 if lock else 0)
    skeleton = hashlib.sha256()
    for _ in range(bones):
        dummy = b[off]
        off += 1
        skeleton.update(bytes([dummy]))
        if not dummy:
            skeleton.update(b[off:off+32].split(b'\0')[0]+b'\0'+b[off+32:off+34])
            off += 34+frames*24
    check(off<=len(b),'Esqueleto ou animação incompleta')
    return dict(malhas=meshes,ossos=bones,acoes=actions,quadros=frames,vertices=vertices,
                triangulos=triangles,texturas=' | '.join(dict.fromkeys(textures)),
                esqueleto=skeleton.hexdigest()[:16] if bones else '',sobra=len(b)-off)


def read_models(entries,node):
    # Optional batch decoder uses the same round schedule as mu_crypto.
    batch = []
    size = 0
    def process():
        if not batch:
            return
        stream = struct.pack('<192I',*mu._LEA_RK)+b''.join(b for _,b in batch)
        result = subprocess.run([node,str(Path(__file__).with_name('audit_lea.cjs'))],
                                input=stream,capture_output=True,check=True).stdout
        check(len(result)==len(stream)-768,'Resposta incompleta')
        check(result[:256]==mu.decrypt_lea256(stream[768:1024]),'LEA divergente')
        pos = 0
        for row,payload in batch:
            yield row,b'BMD\x0a'+result[pos:pos+len(payload)]
            pos += len(payload)
        batch.clear()
    for row,raw in entries:
        try:
            if raw[3]!=10:
                size_on_disk = struct.unpack_from('<I',raw,4)[0]
                check(size_on_disk<=len(raw)-8,'Conteúdo truncado')
            if raw[3]==15 and node and size_on_disk%16==0:
                batch.append((row,raw[8:8+size_on_disk]))
                size += size_on_disk
            else:
                yield row,mu.decrypt_bmd_to_plain(raw)
        except Exception as e:
            row.update(estado='Revisar',nota=str(e))
        if size>=32000000:
            yield from process()
            size=0
    yield from process()


def scan(cache,node):
    archive = zipfile.ZipFile(cache) if cache else None
    paths = sorted(archive.namelist() if archive else
                   (p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob('*') if p.is_file() and p.suffix.lower()=='.bmd'))
    known = json.loads((ROOT/'docs/LOCAL_S22.json').read_text(encoding='utf8'))['files']
    rows = []
    def entries():
        for path in paths:
            p = Path(path)
            row = dict(pasta=p.parent.as_posix(),arquivo=path,bytes=archive.getinfo(path).file_size if archive else (SOURCE/p).stat().st_size,
                       estado='',formato='',sha256='',nota='')
            rows.append(row)
            if p.parent.as_posix()=='Local' and p.stem.lower() in PRIVATE:
                row.update(estado='Excluído',formato='Conexão')
                continue
            try:
                b = archive.read(path) if archive else (SOURCE/p).read_bytes()
                row['sha256'] = hashlib.sha256(b).hexdigest()
                if p.parent.as_posix()=='Local':
                    meta = known[p.name]
                    check(meta['sha256']==row['sha256'],'Versão diferente da importação Local')
                    row.update(estado='Catalogado',formato='Local '+meta['mode'],registros=meta.get('rows',meta.get('nodes')))
                elif b.startswith(b'MAP\x01'):
                    cfg = read_camera_config(SOURCE/p)
                    check(bool(cfg),'Câmera sem configuração')
                    row.update(estado='Lido',formato='Câmera',nota=' | '.join(cfg))
                elif path.lower() in ('item/item.bmd','skill/skill.bmd'):
                    w = 55 if path.lower().startswith('item') else 38
                    check(len(b)%w==0,'Registro incompleto')
                    names = [mu.bux_convert(b[i:i+w]).split(b'\0')[0] for i in range(0,len(b),w)]
                    row.update(estado='Legado',formato='Tabela paralela',registros=len(names),
                               nota=str(sum(bool(n) for n in names))+' nomes preenchidos')
                elif b==b'BMD'+bytes(39):
                    row.update(estado='Vazio',formato='BMD 00')
                elif b.startswith(b'BMD') and len(b)>=4:
                    row.update(formato=f'BMD {b[3]:02X}')
                    yield row,b
                else:
                    row.update(estado='Revisar',nota='Formato desconhecido')
            except Exception as e:
                row.update(estado='Revisar',nota=str(e))
    for row,b in read_models(entries(),node):
        try:
            row.update(model(b))
            row['estado']='Modelo' if row['malhas'] else 'Sem malha'
        except Exception as e:
            row.update(estado='Revisar',nota=str(e))
    if archive:
        archive.close()
    return rows


def write(name,rows):
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=fields,delimiter=';',lineterminator='\n')
        writer.writeheader()
        for r in rows:
            writer.writerow({k:"'"+v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v for k,v in r.items()})


def report(rows):
    OUT.mkdir(exist_ok=True)
    folders = defaultdict(list)
    by_path = {}
    by_name = defaultdict(list)
    hashes = Counter(r['sha256'] for r in rows if r['sha256'])
    for r in rows:
        path = r['arquivo'].casefold()
        folders[r['pasta']].append(r)
        by_path[path]=r
        by_name[Path(path).name].append(r['arquivo'])
        r['copias_identicas']=hashes[r['sha256']]
    refs = []
    for sec in ET.parse(DATA/'Items/ItemList.xml').findall('Section'):
        for item in sec.findall('Item'):
            file = item.get('ModelFile','')
            directory = item.get('ModelPath','').replace('\\','/').strip('/')
            path = (directory+'/'+file).replace('\\','/').casefold().removeprefix('data/')
            normalized = path.rstrip(' .')
            exact = by_path.get(normalized)
            matches = by_name[file.casefold()]
            status = ('Sem BMD indicado' if not normalized.endswith('.bmd') else
                      'Nome normalizado' if exact and path!=normalized else
                      'Direto' if exact else 'Outra pasta' if matches else 'Ausente na base')
            refs.append(dict(id=sec.get('Index')+':'+item.get('Index'),nome=item.get('Name'),referencia=path,
                             estado=status,caminho=exact['arquivo'] if exact else ' | '.join(matches)))
    summary = []
    for folder,items in folders.items():
        summary.append(dict(pasta=folder,total=len(items),bytes=sum(i['bytes'] for i in items),
                            **Counter(r['estado'] for r in items)))
    write('arquivos.csv',rows)
    write('pastas.csv',summary)
    write('itens.csv',refs)
    for entries,k in [(rows,'estado'),(rows,'formato'),(refs,'estado')]:
        print(Counter(r[k] for r in entries))
    print(len(rows),len(summary),sum(hashes.values())-len(hashes))
    print(Counter(r['sobra'] for r in rows if 'sobra' in r).most_common(20))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--cache',type=Path)
    parser.add_argument('--node')
    args = parser.parse_args()
    report(scan(args.cache,args.node))
