# Adds a built Hydro log version to the updates repository, which is where the Update button looks.
# Usage: python3 publish.py <folder with main.js, styles.css, manifest.json> <clone of hydro-log-updates> "What's new line" ["another line" ...]
# Then commit and push. Never change a version that is already published: raise the number instead.
import sys, os, json, hashlib, shutil
src, repo, notes = sys.argv[1], sys.argv[2], sys.argv[3:]
man = json.load(open(src + '/manifest.json')); v = man['version']; out = f'{repo}/versions/{v}'
assert notes, 'say what is new'
assert not os.path.exists(out), v + ' is already published'
assert open(src + '/main.js').read().rstrip().endswith(f'/* Hydro log {v} */'), 'main.js was not built for ' + v
os.makedirs(out); files = {}
for n in ('main.js', 'styles.css', 'manifest.json'):
    shutil.copy(f'{src}/{n}', out); b = open(f'{out}/{n}', 'rb').read(); files[n] = {'size': len(b), 'sha256': hashlib.sha256(b).hexdigest()}
json.dump({'version': v, 'minAppVersion': man['minAppVersion'], 'notes': notes, 'files': files}, open(repo + '/latest.json', 'w'), indent=2, ensure_ascii=False)
print('ready to push:', v)
