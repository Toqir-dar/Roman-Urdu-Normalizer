"""Fetch the pinned public model revisions. The original dataset stays local."""
import urllib.request,shutil,hashlib
from pathlib import Path
refs={'mbert':('google-bert/bert-base-multilingual-cased','3f076fdb1ab68d5b2880cb87a0886f315b8146f8'),'xlmr':('FacebookAI/xlm-roberta-base','e73636d4f797dec63c3081bb6ed5c7b0bb3f2089')}
for line in Path('checksums.txt').read_text().splitlines():
    digest,rel=line.split()
    path=Path(rel)
    path.parent.mkdir(exist_ok=True)
    repo,rev=refs[path.parent.name]
    if not path.exists():
        with urllib.request.urlopen(f'https://huggingface.co/{repo}/resolve/{rev}/{path.name}') as response,path.open('wb') as dest:
            shutil.copyfileobj(response,dest)
    with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==digest,rel
    print('verified',path)
