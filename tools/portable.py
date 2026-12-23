"""Port the review to a static path without changing the canonical production host."""
import os,json,re,hashlib
from pathlib import Path
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
root=Path("dist").resolve()
def local(src, f):
    if not src.startswith('/') or src.startswith('//'):return src
    slug=src[1:]
    if slug in ('','ar/','zh/'): slug+='index.html'
    return os.path.relpath(root/slug, f.parent)
paths=sorted(root.rglob('*.html'))
for f in paths:
    doc=f.read_text()
    doc=re.sub(r'((?:data-file|data-tall)=")([a-z-]+\.mp4)"',r'\1/\2"',doc)
    doc=re.sub(r'((?:src|href|action|poster|data-file|data-tall|data-story)=")(/[^"]*)"',lambda m:m[1]+local(m[2],f)+'"',doc)
    doc=doc.replace('<a rel="nofollow" href="https://rasmy.co/jarvis/">','<a hidden rel="nofollow" href="https://rasmy.co/jarvis/">')
    if f.name=='contact.html':
        label={'ar':'للمعاينة بس. الإرسال المباشر متوقّف هنا.','zh':'预览模式下已停用直接提交。'}.get(f.parent.name,'Preview only. Direct submission is off.')
        doc=re.sub('<button class="btn" type="submit">.*?</button>',f'<p class="preview-msg">{label}</p>',doc)
        doc=doc.replace('method="post" novalidate','method="post" novalidate onsubmit="return false"')
    f.write_text(doc)
path=root/'studio.css'
path.write_text(path.read_text().replace("url('/fonts/", "url('fonts/"))
class Audit(HTMLParser):
    def __init__(self,f):
        super().__init__(); self.f=f; self.ids=[];self.story=[];self.lang=[];self.refs=0
    def handle_starttag(self,tag,a):
        fields=dict(a)
        if fields.get('data-id'):self.ids.append(fields['data-id'])
        if 'data-locale' in fields:self.lang.append(fields['href'])
        for attr in ('src','href','action','poster','data-file','data-tall','data-story'):
            path=fields.get(attr)
            if not path or path.startswith(('https:','mailto:','tel:','#','data:')):continue
            dest=(self.f.parent/unquote(urlsplit(path).path)).resolve()
            if not dest.is_file():raise Exception((str(self.f),path,str(dest)))
            self.refs+=1
            if attr=='data-story':self.story.append(dest)
refs=0
for f in paths:
    a=Audit(f);a.feed(f.read_text())
    assert len(a.lang)==3 and len(set(a.lang))==3,(f,a.lang)
    if f.name=='works.html':
        assert len(a.ids)==len(set(a.ids))==len(set(a.story))==49,f
    refs+=a.refs
print(len(paths),'pages',refs,'paths; all film and locale links verified.')
assets=[]
for f in root.rglob('*'):
    if f.is_file() and f.suffix in ('.svg','.woff2','.webp'):
        raw=f.read_bytes()
        sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        assets.append({'path':str(f.relative_to(root)),'type':'blob','mode':'100644','sha':sha})
Path('/tmp/rasmy-assets.json').write_text(json.dumps(assets))


