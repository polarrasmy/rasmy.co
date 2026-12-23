"""Run after build.py. Check the generated pages without loading remote media."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit, unquote
from cinema import PROGRAMME, GENRES, FEATURES

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'dist' if (ROOT/'dist'/'RASMY.svg').exists() else ROOT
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
                assert (SITE/unquote(urlsplit(url).path.lstrip('/'))).exists(), url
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
        audit=FilmPage(SITE/lang/(page+'.html'))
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

from xml.etree import ElementTree as ET
from urllib.parse import urljoin
from collections import Counter
import re

origin='https://rasmy.co/'
urls=[i.text for i in ET.parse(SITE/'sitemap.xml').findall('.//{*}loc')]
assert len(urls)==len(set(urls))
assert 'Disallow: /jarvis/' in (SITE/'robots.txt').read_text()
def validate_link(url, base):
    absolute=urljoin(base, url)
    if not absolute.startswith(origin):
        return
    path=unquote(urlsplit(absolute).path).lstrip('/')
    expected_file=SITE/path
    if expected_file.is_dir():
        expected_file=expected_file/'index.html'
    assert expected_file.is_file(), (base,url)
class Page(HTMLParser):
    def __init__(self,base,html):
        super().__init__()
        self.base=base
        self.h1=0
        self.canon=[]
        self.og=[]
        self.locales=[]
        self.feed(html)
        self.close()
    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        if tag=='h1': self.h1+=1
        if tag=='link' and a.get('rel')=='canonical': self.canon.append(a['href'])
        if tag=='link' and a.get('hreflang'): self.locales.append(a['hreflang'])
        if a.get('property')=='og:url': self.og.append(a['content'])
        if a.get('property')=='og:image': validate_link(a['content'],self.base)
        for attr in ('src','href','data-story','poster','data-file','data-tall','action'):
            if a.get(attr): validate_link(a[attr],self.base)
files={url: SITE/(url[len(origin):]+('index.html' if url.endswith('/') else '')) for url in urls}
for lang in ('','ar/','zh/'):
    for name in ('rates','fendi','404'):
        files[origin+lang+name+'.html']=SITE/lang/(name+'.html')
for url,file in files.items():
    html=file.read_text()
    assert not any(t in html for t in ('tel:', 'wa.me/', 'data-send="whatsapp"', 'name="phone"', 'Rate-Card', 'name="budget"', 'raw.githack.com')), file
    audit=Page(url,html)
    assert ('noindex' in html)==(url not in urls), file
    if url not in urls: continue
    assert audit.h1==1, (file,audit.h1)
    assert audit.canon==[url] and audit.og==[url], (file,audit.canon,audit.og)
    assert set(audit.locales)=={'en','ar','zh-Hans','x-default'}, file
    assert 'mailto:pola@rasmy.co' in html, file
    if file.name=='index.html':
        assert all(x in html for x in ['muted loop','opening-tall.jpg','connection.mp4','portrait.mp4','867574295','869741265'])
        assert all(x not in html for x in ['id="watch"', 'g-seek', 'Play with sound', 'شغّل بالصوت', '有声播放'])
    if file.name=='contact.html':
        assert 'data-send="email"' in html and 'data-send="copy"' in html
print(len(urls),'indexable pages,',len(files)-len(urls),'excluded. Local links, contact and metadata checked.')
