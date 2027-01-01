"""Run the original scripts without modifying reference results."""
from pathlib import Path
import argparse, hashlib, os, subprocess, sys

root = Path(__file__).resolve().parent
src = root / 'replication'
work = root / 'runs'
data = root / 'data/sentiment_data.zip'
models = {'svm': ['svm/run.py', 'svm/results'], 'lr': ['logistic.py', 'lr'],
          'bilstm': ['lstm.py'], 'mbert': ['encoder.py', 'mbert', 'mbert'],
          'xlmr': ['encoder.py', 'xlmr', 'xlmr']}

def execute(script, *args, cwd=work):
    subprocess.run([sys.executable, src / script, *args], cwd=cwd, check=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task', choices=['verify', 'data', 'all', *models])
    task = parser.parse_args().task
    if task == 'verify':
        execute('verify_all.py', cwd=src)
        return
    if not data.is_file() or hashlib.sha256(data.read_bytes()).hexdigest() != 'dc538b3c0cac72506316cd245111d09d98715dcf3ee8de387f5ce49d1014244d':
        parser.error('Original dataset missing or changed. See data/README.md')
    if task == 'data':
        import csv, io, zipfile
        seen = set()
        with zipfile.ZipFile(data) as archive:
            bad = archive.testzip()
            if bad:
                parser.error(f'Corrupt archive entry {bad}')
            for split in ['train', 'dev', 'test']:
                with archive.open(f'sentiment_data/csv/{split}.csv') as stream:
                    rows = list(csv.DictReader(io.TextIOWrapper(stream, encoding='utf-8-sig')))
                ids = {r['id'] for r in rows}
                if len(ids) != len(rows) or seen.intersection(ids):
                    parser.error(f'Duplicate ID in {split}')
                seen.update(ids)
                print(f'{split}: {len(rows):,} rows')
        with (src / 'tables/paired_predictions.csv').open(encoding='utf-8-sig', newline='') as stream:
            predictions = list(csv.DictReader(stream))
        def keys(records):
            return [(r['id'], r['label'], r['hit_token_limit'].lower()) for r in records]
        if keys(rows) != keys(predictions):
            parser.error('Test rows do not align with the archived predictions.')
        print(f'Checked archive checksum, {len(seen):,} unique IDs and {len(rows):,} test labels and fallback flags.')
        return
    os.environ.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='2',
                      MKL_NUM_THREADS='2', RAYON_NUM_THREADS='2')
    (work / 'svm').mkdir(parents=True, exist_ok=True)
    chosen = list(models) if task == 'all' else [task]
    if {'mbert', 'xlmr'}.intersection(chosen):
        lines = (src / 'checksums.txt').read_text().splitlines()
        (work / 'checksums.txt').write_text(''.join(line+'\n' for line in lines
            if line and line.split()[1].split('/')[0] in chosen))
        execute('download.py')
    for key in chosen:
        script, *options = models[key]
        execute(script, data, *options)
    if task == 'all':
        execute('compare.py', data)
        execute('verify_all.py')

if __name__ == '__main__':
    main()
