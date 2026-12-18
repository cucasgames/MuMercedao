"""Local S22 data reader. Only explicitly selected fields are exported to the browser."""
from pathlib import Path
import collections
import hashlib
import json
import re
import sqlite3
import struct
import xml.etree.ElementTree as ET

import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mu_crypto import bux_convert as decode

ROOT = Path(__file__).resolve().parents[1]
IGCN = ROOT.parent / 'IGCN'
SUITE = IGCN / 'IGC.Server Suite-FULL-22.1.1.0 T2'
LOCAL = SUITE / 'Client/Cliente Test Season 22/Data/Local'
DATA = SUITE / 'Server/Files/Data'
SOURCE = IGCN / 'Source'
PRIVATE = {'serverinfo', 'serverlist', 'serverlistdisplay'}
XML = {'customrank','customtext','dailyreward','itembank','itemoptionsystem_exc','itempricesystem'}
# (record size, bytes reserved at end)
FIXED = {
    'credit': (33,0), 'helpdata': (136,4), 'itemleveltooltip': (114,4),
    'itemsetoption': (468,4), 'itemsettype': (10,4), 'itemtooltip': (136,4),
    'jewelofharmonyoption': (180,0), 'jewelofharmonysmelt': (68,0),
    'masterskilltooltip': (808,4), 'masterskilltreedata': (24,4),
    'npcdialogue': (88,0), 'petdata': (48,4), 'quest': (1000,0),
    'questprogress': (41,0), 'skill': (120,4), 'socketitem': (168,0)
}
COUNTED = {
    'arcabattlebootymix':20,'arcabattlescript':264,'attributevariation':3140,
    'bonusexp':12,'elementalmixlist':12,'excellentcommonoption':120,
    'excellentwingoption':120,'infotooltip':42,'infotooltiptext':258,
    'item':708,'itemsetoptiontext':102,'itemtooltiptext':260,'itemtrsdata':32,
    'monsterskill':48,'movereq':84,'murummycard':60,'murummyoption':8,'murummyslot':11,
    'muunaddoption':40,'muuninfo':60,'muunmeshinfo':300,'muunoption':836,
    'muunrenderinfo':612,'muuntooltipinfo':32,'pentagrammixneedsource':188,
    'playguide':260,'ruudshopviewinfo':240,'skilltooltiptext':808,
    'statoption':52,'statoptiontext':260
}


def check(ok, what):
    if not ok:
        raise ValueError('Formato S22 incompatível: ' + what)


def num(b):
    return int.from_bytes(b,'little')


def txt(b):
    return b.split(b'\0')[0].decode('cp1252','replace').strip().replace('¡¯',"'").replace('#','\n')


def xml_table(b):
    # Match the XML reader supplied with the same client, without storing its key.
    src = (SOURCE/'zSources/ClientDLL/ServerInfo.cpp').read_text(errors='ignore')
    body = src.split('g_btBMDKey[',1)[1].split('{',1)[1].split('}',1)[0]
    key = bytes(int(x,16) for x in re.findall(r'0x([\da-fA-F]{2})\b',body))
    check(len(key)==32,'XML')
    tree = ET.fromstring(bytes(x ^ key[i%32] for i,x in enumerate(b)))
    for node in tree.iter():
        for k in list(node.attrib):
            if re.search('password|token|secret|key|host|address',k,re.I):
                del node.attrib[k]
    return tree


def records(n,b):
    if n == 'jewelofharmonysmelt':
        return [r[0] for r in struct.iter_unpack('68s',decode(b))]
    if n in COUNTED:
        w = COUNTED[n]
        end = len(b) if n in ('monsterskill','movereq') else len(b)-4
        check(num(b[:4])*w == end-4,n)
        b = b[4:end]
    elif n in FIXED:
        w,tail = FIXED[n]
        b = b[:len(b)-tail]
    elif n == 'itemaddoption':
        check(len(b)==11264*16,n)
        return [r[0] for r in struct.iter_unpack('16s',decode(b))]
    elif n in ('mix','mixold'):
        w = 928 if n=='mix' else 864
        counts = struct.unpack('<22I',decode(b[:88]))
        check(sum(counts)*w==len(b)-88,n)
        b = b[88:]
    elif n == 'muunexchange':
        check(sum(struct.unpack('<II',b[:8]))*16+12==len(b),n)
        w,b = 16,b[8:-4]
    elif n == 'evolutionmonsterbox':
        check(num(b[:4])==len(b)-8,n)
        return [decode(b[4:-4])]
    elif n == 'pet':
        check(struct.unpack_from('<III',b)==(100,50,8) and len(b)==3344,n)
        return [decode(b[i:i+416]) for i in range(12,len(b)-4,416)]
    elif n in ('questwords','mapcharacters','formuladata','minimap'):
        rows = []
        pos = 8 if n=='formuladata' else 4 if n=='minimap' else 0
        end = len(b)-(4 if n in ('formuladata','minimap') else 0)
        while pos < end:
            if n=='questwords':
                head = decode(b[pos:pos+6])
                size = num(head[4:])
                check(size>0 and pos+6+size<=end,n)
                rows.append(head+decode(b[pos+6:pos+6+size]))
                pos += 6+size
                continue
            tag = decode(b[pos:pos+4])
            k = 1 if n=='minimap' else 4
            count = num(decode(b[pos+4:pos+4+k]))
            w = {'mapcharacters':4,'formuladata':260,'minimap':120}[n]
            pos += 4+k
            check(pos+count*w<=end,n)
            for _ in range(count):
                rows.append(tag+decode(b[pos:pos+w]))
                pos += w
        check(pos==end,n)
        if n=='formuladata':
            check(len(rows)==num(b[:4]),n)
        return rows
    else:
        raise ValueError(n)
    check(len(b)>0 and len(b)%w==0,n)
    rows = [decode(b[i:i+w]) for i in range(0,len(b),w)]
    if n=='itemtooltiptext':
        rows = [bytes(v^241 for v in r) for r in rows]
    return rows


def load():
    tables,report = {},{}
    for p in sorted(LOCAL.glob('*.bmd')):
        n = p.stem.lower()
        b = p.read_bytes()
        alt = SOURCE/'zClient/Data/Local'/p.name
        entry = report[p.name] = dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),
            sameAsSource=alt.exists() and b==alt.read_bytes())
        if n in PRIVATE:
            entry['mode']='private'
            continue
        if n in XML:
            tree = xml_table(b)
            tables[n] = [ET.tostring(tree)]
            entry.update(mode='xml',nodes=sum(1 for _ in tree.iter()))
        else:
            tables[n] = records(n,b)
            entry.update(mode='records',rows=len(tables[n]))
    check(set(tables)==set(COUNTED)|set(FIXED)|XML|{
        'mix','mixold','itemaddoption','evolutionmonsterbox','pet','muunexchange',
        'formuladata','mapcharacters','minimap','questwords'},'Data/Local')
    return tables,report


FIELDS = {'DamageMin':604,'DamageMax':606,'Defense':610,'AttackSpeed':614,'Durability':616,
          'MagicPower':624,'ReqStrength':636,'ReqDexterity':638,'ReqEnergy':640,'ReqVitality':642,
          'ReqCommand':644,'ReqLevel':646,'SkillIndex':600,'TwoHand':595}


def key(r):
    return f'{num(r[:2])}:{num(r[2:4])}'


def clean(s):
    # A template with no runtime value is a description of a possible option.
    return re.sub(r'%(?:[+-]?\d*\.?\d*)[difus]', '…',s).replace('%%','%').strip()


def catalog(t,db):
    xml = ET.parse(DATA/'Items/ItemList.xml')
    items = {f"{s.get('Index')}:{r.get('Index')}":r for s in xml.findall('Section') for r in s.findall('Item')}
    options = {(int(e.get('Cat')),int(e.get('Index'))):e for e in
               ET.parse(DATA/'Items/ItemOptionManager.xml').iter('Item') if e.get('Cat') is not None}
    special = {(int(e.get('Cat')),int(e.get('Index'))):e for e in
               ET.parse(DATA/'Items/Item380Option.xml').iter('Item')}
    options.update(special)
    level_variants = []
    templates = {num(r[:2]):txt(r[2:258]) for r in t['itemtooltiptext']}
    definitions = {key(r):r for r in t['itemtooltip'] if r[4]}
    sets = {i:txt(r[64:128]) for i,r in enumerate(t['itemsetoption']) if r[0]}
    by_set = collections.defaultdict(list)
    mismatches = collections.defaultdict(list)
    active = {'items':{}, 'skills':{}}
    guide = {}
    seen = set()
    for r in t['item']:
        index,cat,idx = struct.unpack_from('<IHH',r)
        k = key(r[4:8])
        check(index==cat*512+idx and k not in seen and k in items,k)
        seen.add(k)
        name = txt(r[528:592])
        canonical = items[k]
        vals = {}
        for field,pos in FIELDS.items():
            size = 1 if field in ('TwoHand','AttackSpeed') else 2
            val = num(r[pos:pos+size])
            vals[field] = val
            if canonical.get(field) is not None and int(canonical.get(field))!=val:
                mismatches[field].append(k)
        if name!=canonical.get('Name'):
            mismatches['name'].append(k)
        tip = definitions.get(k)
        lines = []
        if tip:
            variant = num(tip[74:76])
            if variant < len(t['itemleveltooltip']):
                record = t['itemleveltooltip'][variant]
                if num(record[:2])==variant:
                    desc = [clean(templates[x]) for x,_,_ in struct.iter_unpack('<HBB',record[70:114]) if x in templates]
                    if desc:
                        level_variants.append(dict(name=name,id=k,description='\n'.join(desc)))
            for ref,color,_ in struct.iter_unpack('<HBB',tip[76:136]):
                if ref==65535:
                    continue
                s = templates.get(ref)
                if s and not re.search(r'%(?!%)(?:[+-]?\d*\.?\d*)[difus]',s) and ref>23:
                    lines.append([clean(s),color])
        prefixes = []
        for sid in struct.unpack_from('<4H',t['itemsettype'][index]):
            if sid and sid in sets:
                prefixes.append(sets[sid])
                by_set[sid].append(name)
        opt = struct.unpack('<6Hi',t['itemaddoption'][index])
        duration = 0
        if any(opt):
            e = options.get((cat,idx))
            if e is not None and tuple(int(e.get(f,'0')) for f in
                    ('Option1','Value1','Option2','Value2','Time'))==(*opt[:4],opt[-1]):
                duration = max(0,opt[-1])
            else:
                mismatches['additionalOption'].append(k)
        row = {'name':name,'id':k}
        if lines:
            row['lines'] = lines
        if duration:
            row['seconds'] = duration
        if prefixes:
            row['sets'] = prefixes
        if k in db['items']:
            active['items'][k] = row
        guide[k] = dict(row,stats={f:v for f,v in vals.items() if v})
    check(seen==set(items),'ItemList.xml')
    skill_xml = {e.get('Index'):e for e in ET.parse(DATA/'Skills/SkillList.xml').iter('Skill')}
    skills = {}
    for r in t['skilltooltiptext']:
        sid = str(num(r[:2]))
        skill = {'id':sid,'name':txt(r[2:258]),'description':clean(txt(r[268:524])),
                 'learn':clean(txt(r[532:788]))}
        if int(sid)<len(t['skill']):
            base = t['skill'][int(sid)]
            if any(base):
                values = struct.unpack_from('<5H',base,32)
                if sid in skill_xml:
                    for field,val in zip(('ReqLevel','Damage','ManaUsage','BPUsage','Distance'),values):
                        if int(skill_xml[sid].get(field,'0'))!=val:
                            mismatches['skill'+field].append(sid)
                skill['stats'] = dict(zip(('ReqLevel','Damage','Mana','AG','Distance'),values))
        skills[sid] = skill
        if sid in db['skills']:
            active['skills'][sid] = skill
            if db['skills'][sid]['name']!=skill['name']:
                mismatches['skillName'].append(sid)
    check(set(active['skills'])==set(db['skills']),'skills')
    check(len(active['items'])==len(db['items']),'itens em uso')
    def texts(n,start,end):
        return list(dict.fromkeys(clean(txt(r[start:end])) for r in t[n] if r[start] and txt(r[start:end])))
    lang = ET.fromstring(t['customtext'][0])
    def messages(group):
        return {e.get('ID'): e.get('Text','').strip().replace('¡¯',"'") for e in lang.find(group)}
    rewards = messages('DailyReward')
    maps = messages('MapName')
    points = collections.defaultdict(list)
    for r in t['minimap']:
        world,kind,x,y = struct.unpack_from('<4I',r)
        if x<=255 and y<=255:
            points[world].append(f'({x}, {y})')
    info = {num(r[:2]):clean(txt(r[2:258])) for r in t['infotooltiptext']}
    notes = []
    for r in t['infotooltip']:
        lines = [info[x] for x,_ in struct.iter_unpack('<HH',r[2:]) if x in info]
        if lines:
            notes.append(dict(name=lines[0],description='\n'.join(lines[1:])))
    categories = {
        'Guia do cliente':notes,
        'Dicas por nível':level_variants,
        'Itens 380':[guide[f'{cat}:{idx}'] for cat,idx in special if f'{cat}:{idx}' in guide],
        'Pets':[guide[f'13:{num(r[:4])}'] for r in t['pet'] if f'13:{num(r[:4])}' in guide],
        'Pontos do minimapa':[dict(name=maps.get(str(i)) or f'Mapa {i}',description=' · '.join(points[i])) for i in points],
        'Banco de itens':[dict(name=e.get('Name'),description='Limite base '+e.get('BaseMaxItemCount','')) for e in
                          ET.fromstring(t['itembank'][0]).iter('Bank') if e.get('Enable')=='1'],
        'Calendário de referência':[dict(name='Dia '+e.get('Number'),description=rewards[e.get('LangID')]) for e in
                          ET.fromstring(t['dailyreward'][0]).iter('Day') if e.get('LangID') in rewards],
        'Efeitos':list(dict.fromkeys(clean(v) for v in messages('BuffToolTip').values() if v)),
        'Conjuntos': [{'name':sets[i],'description':', '.join(dict.fromkeys(names))} for i,names in sorted(by_set.items())],
        'Opções de conjuntos': texts('itemsetoptiontext',1,101),
        'Excellent':texts('excellentcommonoption',2,102),
        'Excellent · asas':texts('excellentwingoption',2,102),
        'Harmony':texts('jewelofharmonyoption',4,64),
        'Socket':texts('socketitem',12,76),
        'Muun':texts('muunoption',13,269),
        'Atributos':texts('statoptiontext',4,260),
        'Informações':texts('infotooltiptext',2,258),
        'Master Skills':[{'id':str(num(r[:2])),'name':clean(txt(r[70:326]))} for r in t['masterskilltooltip'] if r[70]],
        'Mapas':texts('movereq',36,68),
        'Missões':texts('quest',6,38),
        'Ruud':texts('ruudshopviewinfo',68,168),
    }
    dialogues = [dict(id=str(num(r[:4])),name=txt(r[6:]).replace(';','\n')) for r in t['questwords'] if r[6]]
    return active,list(guide.values()),list(skills.values()),categories,mismatches,dialogues


def export(db):
    t,report = load()
    active,items,skills,categories,diffs,dialogues = catalog(t,db)
    out = ROOT/'client/assets/data'
    out.mkdir(exist_ok=True,parents=True)
    def save(p,v):
        p.write_text(json.dumps(v,ensure_ascii=False,separators=(',',':')),encoding='utf8')
    for name,data in [('local',active),('items',items),('skills',skills),('guide',categories),('dialogues',dialogues)]:
        save(out/f's22-{name}.json',data)
    # Offline inspection only. No raw tables or XML configuration go to the public host.
    with sqlite3.connect(ROOT/'tools/local-s22.db') as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS records(source TEXT, rowid_in_file INTEGER, payload BLOB, PRIMARY KEY(source,rowid_in_file))')
        conn.execute('DELETE FROM records')
        conn.executemany('INSERT INTO records VALUES(?,?,?)',
                         ((n,i,r) for n,rows in t.items() for i,r in enumerate(rows)))
    audit = {'source':LOCAL.relative_to(IGCN).as_posix(),'files':report,'differences':diffs,
             'catalog':{'items':len(items),'skills':len(skills),**{k:len(v) for k,v in categories.items()}}}
    (ROOT/'docs/LOCAL_S22.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(audit['catalog'], {k:len(v) for k,v in diffs.items()})


if __name__=='__main__':
    export(json.loads((ROOT/'server/data/game_db.json').read_text(encoding='utf8')))
