import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
c = d['content'] if 'content' in d else d
t = ''.join(e['textRun']['content'] for x in c['tabs'][0]['documentTab']['body']['content'] if 'paragraph' in x for e in x['paragraph']['elements'] if 'textRun' in e)
i = t.rfind(sys.argv[2])
print(t[i:] if i >= 0 else t[-3000:])
