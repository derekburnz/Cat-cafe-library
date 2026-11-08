import json, re, sys, time, uuid, urllib.parse, subprocess
def norm(s):
    s = re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', s)
    s = re.sub(r'[^a-z0-9 ]', ' ', s.lower())
    return ' '.join(s.split())
def search(q, pages=2):
    out=[]; tok=''; sid=str(uuid.uuid4())
    for _ in range(pages):
        url='https://apis.roblox.com/search-api/omni-search?'+urllib.parse.urlencode({'searchQuery':q,'sessionId':sid,'pageType':'all','pageToken':tok})
        r=subprocess.run(['curl','-sS',url],capture_output=True,text=True)
        try: d=json.loads(r.stdout)
        except Exception: break
        for g in d.get('searchResults',[]):
            for c in g.get('contents',[]) or []:
                if c.get('contentType','Game')=='Game' or 'universeId' in c:
                    out.append({'name':c.get('name',''),'players':c.get('playerCount',0),'up':c.get('totalUpVotes',0),'u':c.get('universeId')})
        tok=d.get('nextPageToken') or ''
        if not tok: break
        time.sleep(0.4)
    return out
if __name__=='__main__':
    res={}
    for q in [l.strip() for l in open(sys.argv[1]) if l.strip()]:
        r=search(q); nq=norm(q)
        exact=[x for x in r if norm(x['name'])==nq]
        near=[x for x in r if nq in norm(x['name']) and x not in exact]
        res[q]={'exact':exact,'near':near,'top':r[:5]}
        def fmt(xs): return '; '.join(f"{x['name']} ({x['players']} on, {x['up']} up)" for x in xs[:4])
        print(f"## {q}\n  exact: {fmt(exact) or '-'}\n  contains: {fmt(near) or '-'}\n  top: {fmt(r[:3])}")
        time.sleep(0.4)
    json.dump(res,open(sys.argv[1]+'.json','w'),indent=1)
