"""Validate this curated release's inventory and editorial references.

This is not a copyright determination, exhaustive secret scan, or proof check.
"""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
MANIFEST='knowledge/manifest.json'
ALLOWED_SUFFIXES={'.md','.json','.py','.cff'}
SPECIAL={'LICENSE','.gitignore'}
EXCLUDED_DIRS={'.git','__pycache__','.venv','.pytest_cache'}
HISTORICAL={'OPEN','PROOF_CANDIDATE','REFUTATION_CANDIDATE','CONDITIONAL_TRANSFER_CANDIDATE','CONDITIONAL_ON_RH_CANDIDATE'}


def safe_path(value):
    p=PurePosixPath(value)
    if not p.parts or p.is_absolute() or '..' in p.parts or '\\' in value:
        raise ValueError('unsafe relative path')
    result=ROOT.joinpath(*p.parts)
    if not result.is_file() or result.is_symlink() or not result.resolve().is_relative_to(ROOT):
        raise ValueError('missing or unsafe file: '+value)
    return result


def inventory():
    result={}
    for p in sorted(ROOT.rglob('*')):
        rel=p.relative_to(ROOT).as_posix()
        if any(x in EXCLUDED_DIRS for x in p.relative_to(ROOT).parts):continue
        if p.is_symlink():raise ValueError('unexpected symlink: '+rel)
        if not p.is_file() or rel==MANIFEST:continue
        if p.suffix not in ALLOWED_SUFFIXES and rel not in SPECIAL:
            raise ValueError('unexpected file type: '+rel)
        data=p.read_bytes()
        data.decode('utf-8',errors='strict')
        result[rel]=hashlib.sha256(data).hexdigest()
    return result


def check():
    actual=inventory()
    if actual!=json.loads(safe_path(MANIFEST).read_text(encoding='utf-8')):
        raise ValueError('inventory differs from release manifest')
    claims=json.loads(safe_path('knowledge/claims.json').read_text(encoding='utf-8'))
    expected={*(f'A01-F{i:02}' for i in range(1,6)),*(f'A02-C{i:02}' for i in range(1,6)),
              *(f'A03-C{i:02}' for i in range(1,6)),'A03-N08','A03-N09',*(f'A04-C{i}' for i in range(1,6))}
    if len(claims)!=22 or {c['id'] for c in claims}!=expected:
        raise ValueError('unexpected claim IDs')
    catalog=safe_path('RESULTS.md').read_text(encoding='utf-8')
    for c in claims:
        if c['historical_status'] not in HISTORICAL or c['public_status']!='UNVERIFIED_HISTORICAL_QUESTION':
            raise ValueError('unapproved historical or review status')
        if not all(isinstance(c[k],str) and c[k].strip() for k in ('title','question','review_target')):
            raise ValueError('incomplete claim')
        if not c['reading'].startswith('research/'):
            raise ValueError('invalid research route')
        safe_path(c['reading'])
        if f"## {c['id']} — {c['title']}" not in catalog or c['question'] not in catalog or c['review_target'] not in catalog:
            raise ValueError('catalog and JSON diverge')
        row = f"| {c['id']} | [{c['title']}]({c['reading']}) | {c['historical_status']} |"
        if catalog.splitlines().count(row) != 1:
            raise ValueError('catalog table and JSON diverge: '+c['id'])
    rows = re.findall(r'^\| (A\d{2}-[A-Z]\d+) \|', catalog, flags=re.MULTILINE)
    if len(rows) != 22 or set(rows) != expected:
        raise ValueError('unexpected catalog table IDs')
    citation = safe_path('CITATION.cff').read_text(encoding='utf-8')
    readme = safe_path('README.md').read_text(encoding='utf-8')
    version = re.search(r'^version: (\d+\.\d+\.\d+)$', citation, re.MULTILINE)
    if not version or f'Current edition: **v{version.group(1)}**.' not in readme:
        raise ValueError('README and citation versions diverge')
    count=0
    for name in actual:
        if not name.endswith('.md'):continue
        p=safe_path(name)
        for url in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            if '://' in url or url.startswith('#'):continue
            target=(p.parent/url.split('#')[0]).resolve()
            if not target.is_relative_to(ROOT) or not target.is_file():
                raise ValueError('broken editorial link: '+name+' -> '+url)
            count+=1
    return {'inventory_files':len(actual),'claim_ids':len(claims),'relative_links_checked':count,
            'status':'PASS_INVENTORY_AND_CATALOG_ONLY'}


if __name__=='__main__':print(json.dumps(check(),indent=2))
