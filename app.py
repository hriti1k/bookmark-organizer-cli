import argparse,json
from pathlib import Path
from urllib.parse import urlsplit

def add(items,title,url,tag):
    p=urlsplit(url)
    if p.scheme not in ('http','https') or not p.hostname or not title.strip():raise ValueError('HTTP(S) URL and title required')
    if any(x['url']==url for x in items):raise ValueError('Duplicate URL')
    return items+[{'title':title.strip(),'url':url,'tag':tag.strip()}]
def search(items,query):
    q=query.casefold();return [x for x in items if q in (' '.join(x.values())).casefold()]
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--store',default='bookmarks.local.json');p.add_argument('--add',nargs=3,metavar=('TITLE','URL','TAG'));p.add_argument('--search',default='');a=p.parse_args();path=Path(a.store)
    items=json.loads(path.read_text()) if path.exists() else []
    if a.add:
        try:items=add(items,*a.add)
        except ValueError as e:p.error(str(e))
        path.write_text(json.dumps(items,indent=2))
    print(json.dumps(search(items,a.search),indent=2))
