"""Run after build.py. Check the generated pages without loading remote media."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit, unquote
from cinema import PROGRAMME, GENRES, FEATURES

ROOT=Path(__file__).resolve().parents[1]
expected={m['id']:m for m in PROGRAMME}
legacy=json.loads((ROOT/'tools/pages/films.json').read_text(encoding='utf-8'))

class FilmPage(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.movies=[]
        self.posters=0
        self.links=[]
        self.picks=[]
        self.page=path
        self.kinds=[]
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        assert tag!='iframe', 'Embedded player before interaction'
        for attr in ('src','href','data-story'):
            url=a.get(attr,'')
            if url.startswith('/'):
                assert (ROOT/unquote(urlsplit(url).path.lstrip('/'))).exists(), url
        if 'data-kind' in a: self.kinds.append(a['data-kind'])
        if 'data-id' in a:
            i=a['data-id']
            assert expected[i]['category']==a['data-genre']
            assert bool(a['data-story'])
            self.movies.append(i)
        if 'data-film' in a:
            i=a['data-film']
            assert a['href']=='https://vimeo.com/'+i
            (self.picks if a['class']=='ticket' else self.links).append(i)
        if tag=='img' and self.movies and len(self.movies)>self.posters:
            assert a.get('src') and a['loading']=='lazy'
            self.posters+=1

for lang in ('','ar','zh'):
    for page in ('works',):
        audit=FilmPage(ROOT/'dist'/lang/(page+'.html'))
        assert audit.kinds==list(GENRES)
        assert audit.posters==len(audit.movies)==len(expected)
        assert set(audit.movies)==set(expected) and audit.movies==audit.links
        assert audit.picks==([p[0] for p in FEATURES] if page=='index' else [])
        print(lang or 'en',page,len(audit.movies),'films',len(audit.picks),'features')


for record in PROGRAMME:
    if record["title"].startswith("HAVAL"):
        assert record['ar']==record['title']
        assert all(key in record['search'] for key in ['هافال','هفال','هاڤال'])
print("HAVAL titles and Arabic search checked")

for file in (ROOT/'dist').rglob('*.html'):
    html=file.read_text()
    assert not any(t in html for t in ('tel:', 'wa.me/', 'data-send="whatsapp"', 'name="phone"', 'Rate-Card', 'name="budget"')), file
    assert 'mailto:pola@rasmy.co' in html, file
    if file.name=='contact.html':
        assert 'data-send="email"' in html and 'data-send="copy"' in html
print("All pages have email contact. No phone links or public rate cards.")
