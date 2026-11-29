#!/usr/bin/env python3
"""Install the V1.0 mantra library into an existing SIVORA GROUP website checkout."""
from pathlib import Path
import argparse, shutil, re, sys
p=argparse.ArgumentParser(description=__doc__);p.add_argument('website',help='Folder containing the existing divyam.html');args=p.parse_args()
root=Path(args.website).expanduser().resolve(); package=Path(__file__).resolve().parent; target=root/'divyam.html'
if not target.is_file():sys.exit('ERROR: existing divyam.html not found. No files changed.')
text=target.read_bytes().decode('utf-8'); section=(package/'divyam-mantra-section.html').read_text(encoding='utf-8'); link=(package/'hero-link.html').read_text(encoding='utf-8')
start='<!-- SIVORA DIVYAM MANTRA MASTER DATA V1.0 BEGIN -->';end='<!-- SIVORA DIVYAM MANTRA MASTER DATA V1.0 END -->'
if start in text:
    if text.count(start)!=1 or text.count(end)!=1:sys.exit('ERROR: ambiguous existing library markers. No files changed.')
    text=re.sub(re.escape(start)+r'.*?'+re.escape(end),lambda _:section.rstrip(),text,count=1,flags=re.S)
else:
    match=re.search(r'<section\b[^>]*\bid=[\"\']official-documents[\"\'][^>]*>',text,re.I)
    if not match:sys.exit('ERROR: official-documents section not found. No files changed.')
    text=text[:match.start()]+section+text[match.start():]
if link not in text:
    anchor='<a class="btn secondary" href="#official-documents">Download Official Documents</a>'
    if anchor in text:text=text.replace(anchor,anchor+link,1)
    else:print('NOTE: hero link not inserted (existing hero differs); library section still inserted.')
backup=root/'divyam.html.before-mantra-v1.bak'
if not backup.exists():shutil.copy2(target,backup)
shutil.copytree(package/'mantra-library',root/'mantra-library',dirs_exist_ok=True)
temp=root/'divyam.html.sdm-tmp';temp.write_bytes(text.encode('utf-8'));temp.replace(target)
print('Installed: divyam.html + mantra-library/');print('Original backup:',backup);print('Upload ONLY divyam.html and mantra-library/ to the website. Do not commit the backup.')
