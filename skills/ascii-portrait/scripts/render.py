"""Pack model-drawn paths into a portable, offline player."""
from pathlib import Path
import sys, json, re

def build(data):
    for key in ('human', 'ai'):
        p = data[key]
        p['mode'] = 'color' if key == 'human' else 'ai'
        if not isinstance(p['lines'],list) or len(p['lines']) != 3 or not all(isinstance(s,str) and 0<len(s)<=120 for s in [p['title'],*p['lines']]):
            raise ValueError('Provide a title and three short lines')
        if not -10 <= p['tilt'] <= 10 or not 1 <= p['tempo'] <= 4:
            raise ValueError('Invalid motion range')
        if not 8 <= len(p['layers']) <= 64:
            raise ValueError('Expected 8 to 64 layers')
        motions = {l['motion'] for l in p['layers']}
        if not {'eyes','mouth'} <= motions <= {'head','eyes','hair','body','mouth'}:
            raise ValueError('Check animation layers')
        for l in p['layers']:
            if not re.fullmatch(r'M[MLHVCQZ0-9 ,.-]{3,899}',l['d']) or not re.fullmatch('#[0-9a-fA-F]{6}',l['color']) or not 0 <= l['stroke'] <= 25:
                raise ValueError('Check path, color and stroke')
        p['title'] = p['title'].strip()
        p['lines'] = [' '.join(line.split()) for line in p['lines']]
        if key == 'ai' and (len(p['layers']) < 24 or sum(l['stroke'] == 0 for l in p['layers']) < 8):
            raise ValueError('Redraw the AI version as a dimensional human portrait with 30–55 layers and at least 8 solid filled planes. Include midtone face, eyes, nose, cheek shadows, lips and hair highlights.')
    payload = json.dumps(data,ensure_ascii=True,allow_nan=False).replace('<',r'\u003c')
    template = (Path(__file__).resolve().parents[1]/'assets'/'player.html').read_text(encoding='utf8')
    return template.replace('/*DRAWINGS*/null',payload)

if __name__ == '__main__':
    src,dest=map(Path,sys.argv[1:])
    result = build(json.loads(src.read_text(encoding='utf8')))
    with dest.open('x',encoding='utf8') as output:
        output.write(result)
