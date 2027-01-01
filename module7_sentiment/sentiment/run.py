"""Default: verify saved predictions. --refit retrains sparse models and updates all tables."""
from pathlib import Path
import subprocess,sys,argparse
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--refit',action='store_true',help='Rebuild sparse models in place. Retain fixed neural predictions.')
args=p.parse_args()
root=Path(__file__).resolve().parents[1]
def run(name,*args):
    subprocess.run([sys.executable,str(root/'sentiment'/name),*args],cwd=root,check=True)
if args.refit:
    run('common.py')
    for a in ['raw','rules','llm']:run('sparse_models.py',a)
    run('sparse_models.py')
    run('classifier.py','--export')
    run('analyze.py')
    run('sensitivity.py')
if not all((root/'results/sentiment/module7'/f'nbsvm_{arm}.npz').exists() for arm in ['raw','rules','llm']):
    run('classifier.py','--export')
run('verify.py')
run('classifier.py','--check')
