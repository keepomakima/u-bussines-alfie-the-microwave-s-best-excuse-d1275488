import json, os, subprocess, sys
cred = json.load(open(os.path.expanduser('~/.makefun/credentials')))
key = cred['keys']['https://make.fun']['key']
slug = 'u-bussines-alfie-the-microwave-s-best-excuse-d1275488'
base = 'https://make.fun/api'
wd = os.path.dirname(os.path.abspath(__file__))
def get(path, out, bearer=False):
    hdr = ['-H', f'Authorization: Bearer {key}'] if bearer else ['-H', f'x-api-key: {key}']
    r = subprocess.run(['curl','-s','--retry','3','--compressed','-H','Accept: application/json']+hdr+[base+path], capture_output=True, text=True)
    open(os.path.join(wd,out),'w').write(r.stdout)
    print(out, 'bytes', len(r.stdout), 'rc', r.returncode)
get(f'/competitions/{slug}', 'competition.json', bearer=True)
get(f'/competitions/{slug}/quota', 'quota.json')
get(f'/competitions/{slug}/rounds', 'rounds.json')
get(f'/competitions/{slug}/requirements', 'requirements.json')
get(f'/competitions/{slug}/leaderboard?phase=dev&rows=all', 'lb-dev.json', bearer=True)
