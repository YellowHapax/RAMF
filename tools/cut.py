#!/usr/bin/env python3
"""Cuts the room lists in cards/ into slices a Second Life script can read, and writes each shelf's index.

    python3 tools/cut.py          from the top of the repository

cards/<shelf>/<room>.txt        the lists as they are written. Change these
<shelf>/index.txt               name;edition;slices;parts, one line a room, in name order
<shelf>/<edition>-<n>.txt       the slices. The edition is made from the text itself, so a changed room gets new files and nobody
                                can be handed half of the old list and half of the new
shelves.txt                     name;folder, one line a building, from cards/shelves.txt

Slices of editions no longer in the index are left alone, since GitHub can hand out an old index for five minutes. --tidy removes them.
Lamed"""
import hashlib,os,re,sys
TOP=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));MOST=3000          # bytes a slice. The builder asks for up to 4096, and keeps each in one 4095-byte pocket
def put(path,text):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,'w',encoding='utf-8',newline='\n') as f: f.write(text)
def cut(text):
    out=[];cur=''
    for l in text.split('\n'):
        l=l.strip()
        if not l or l[0]=='#': continue                     # notes are for people; the builder skips them anyway
        if len((cur+'\n'+l).encode())>MOST: out.append(cur);cur=l
        else: cur=cur+'\n'+l if cur else l
    return out+[cur]
def main():
    shelves=[l.strip().split(';') for l in open(os.path.join(TOP,'cards','shelves.txt'),encoding='utf-8') if l.strip() and l[0]!='#'];keep={}
    for name,folder in shelves:
        assert re.fullmatch('[a-z0-9-]+',folder),folder;rows=[];src=os.path.join(TOP,'cards',folder);keep[folder]={'index.txt'}
        for f in sorted((x for x in os.listdir(src) if x.endswith('.txt')),key=str.lower):
            room=f[:-4];assert ';' not in room;text=open(os.path.join(src,f),encoding='utf-8-sig').read().replace('\r\n','\n');s=cut(text);lines='\n'.join(s).split('\n')
            parts=[l for l in lines if l.split(';')[0] not in('finish','align')];bad=[l for l in parts if l.count(';')!=11]
            if bad: sys.exit(f'{folder}/{f}: a part needs 12 fields: {bad[0]}')
            if len(parts)>255: sys.exit(f'{folder}/{f}: {len(parts)} parts is more than one linkset holds')
            ed=hashlib.sha256('\n'.join(lines).encode()).hexdigest()[:10]
            for i,t in enumerate(s,1): put(os.path.join(TOP,folder,f'{ed}-{i}.txt'),t);keep[folder].add(f'{ed}-{i}.txt')
            rows.append(f'{room};{ed};{len(s)};{len(parts)}')
        put(os.path.join(TOP,folder,'index.txt'),'\n'.join(rows)+'\n');assert len('\n'.join(rows))<4000,'too many rooms on one shelf'
        print(f'{folder}: {len(rows)} rooms, {len(keep[folder])-1} slices')
        if '--tidy' in sys.argv:
            for x in os.listdir(os.path.join(TOP,folder)):
                if re.fullmatch('[0-9a-f]{10}-[0-9]+[.]txt',x) and x not in keep[folder]: os.remove(os.path.join(TOP,folder,x));print('  gone',x)
    put(os.path.join(TOP,'shelves.txt'),'\n'.join(';'.join(s) for s in shelves)+'\n')
if __name__=='__main__': main()
