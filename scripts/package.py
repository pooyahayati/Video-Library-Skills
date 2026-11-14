#!/usr/bin/env python3
"""Build a reproducible mother-skill ZIP without caches or third-party skill bodies."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT=Path(__file__).resolve().parents[1]

def build(output):
    skill=ROOT/'skills/video-library-skills'
    version=json.loads((skill/'catalog.json').read_text(encoding='utf-8'))['version']
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    archive=output/('video-library-skills-'+version+'.zip')
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(skill.rglob('*')):
            if not p.is_file() or '__pycache__' in p.parts or p.suffix in ('.pyc','.bak'):
                continue
            if p.is_symlink():raise ValueError('Symlinks are not package assets')
            rel=Path('video-library-skills')/p.relative_to(skill)
            item=zipfile.ZipInfo(rel.as_posix(),date_time=(2026,1,1,0,0,0))
            item.compress_type=zipfile.ZIP_DEFLATED
            item.external_attr=0o100644<<16
            data=p.read_bytes()
            if p.suffix in ('.md','.py','.json','.yaml','.yml'):
                data=data.replace(b'\r\n',b'\n')
            z.writestr(item,data)
    checksum=hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix('.zip.sha256').write_text(checksum+'  '+archive.name+'\n',encoding='ascii')
    print(json.dumps({'archive':str(archive.resolve()),'sha256':checksum}))
    return archive

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True)
    build(p.parse_args().out)
