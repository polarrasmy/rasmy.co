from pathlib import Path
import json
from html import escape as e, unescape
import cinema
films = {f['id']:f for f in cinema.PROGRAMME}
sets = json.loads((Path(__file__).parent/'pages/collections.json').read_text())
def route_name(k, posters):
    return next((p[0] for p in posters if p[1]==k),'film-'+k)
def art(k, posters):
    return next(('/'+p[2] for p in posters if p[1]==k),films[k].get('thumb','').replace('_295x166','_640x360'))
def box(k, posters):
    return f'<img src="{e(art(k,posters))}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
def title(k,lang):
    return e(films[k].get(lang,films[k]['title']))
def time(ids):
    n = sum(int(films[k]['duration'].split(':')[0])*60+int(films[k]['duration'].split(':')[1]) for k in ids)
    return f'{n//60}:{n%60:02}'
def language(name,lang,route,L):
    langs={'en':'English','ar':'العربية','zh':'简体中文'}
    group = ''.join(f'<a data-locale hreflang="{code}" href="{route(name,code)}" lang="{code}" dir="auto" '+('aria-current="true"' if code==lang else '')+'>'+v+'</a>' for code,v in langs.items())
    return f'''<div class="langbox"><button id="language" aria-expanded="false" aria-controls="languages" aria-label="{L('Change language','تغيير اللغة','切换语言')} · {langs[lang]}"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55" aria-hidden="true"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4.6" ry="10"/><path d="M2 12h20"/></svg><span>{langs[lang]}</span><i></i></button><div id="languages" hidden>{group}</div></div>'''
def toggle(L):
    return f'''<button class="motion-switch" aria-label="{L('Pause previews','وقّف المعاينات','暂停预览')}" data-pause="{L('Pause previews','وقّف المعاينات','暂停预览')}" data-resume="{L('Play previews','شغّل المعاينات','播放预览')}"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><rect x="5" y="4" width="5" height="16" rx="1.4"/><rect x="14" y="4" width="5" height="16" rx="1.4"/></svg>{cinema.icon('play')}</button>'''
def details(k,posters,route,L):
    return f'''<a class="notes" aria-label="{L('Film details','تفاصيل الفيلم','影片详情')}" href="{route(route_name(k,posters))}"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="9.5"/><path d="M12 11v5" stroke-linecap="round"/><circle cx="12" cy="7.6" r="1.1" fill="currentColor" stroke="none"/></svg></a>'''
def collection_list(lang, posters, route, L, home=False):
    cards=[]
    for c in sets:
        k=c['ids'][0]
        label=L(*c['titles'])
        cards.append(f'''<a class="chapter" href="{route(c['slug'])}"><span class="ch-art" data-motion="{k}">{box(k,posters)}</span><span class="runtime" dir="ltr">{time(c['ids'])}</span><div class="chapter-txt"><h2>{e(label)}</h2><p>{e(L(*c['lines']))}</p></div></a>''')
    return '<div class="chapters">'+''.join(cards)+'</div>'
def collections(lang,posters,route,L,page):
    titleHub=L('Collections','مجموعات الأفلام','影单')
    desc=L('Four ways into the film archive.','أربع اختيارات من الأرشيف، كل مجموعة ليها مزاجها.','从四份精选影单走进作品库。')
    page('collections',titleHub,desc,f'<header class="chapter-title"><h1>{titleHub}</h1><p>{desc}</p></header>'+collection_list(lang,posters,route,L))
    for j,c in enumerate(sets):
        k=c['ids'][0]
        group=cinema.render(lang,posters,route,False,c['ids'])
        label=e(L(*c['titles']))
        line=e(L(*c['lines']))
        nxt=sets[(j+1)%len(sets)]
        head=f'''<section class="volume"><div class="vol-bg" data-motion="{k}">{box(k,posters)}</div><div><a class="overline" href="{route('collections')}">{titleHub}</a><h1>{label}</h1><p>{line}</p><a class="ticket" href="https://vimeo.com/{k}" data-film="{k}">{cinema.icon('play')}{L('Play collection','شغّل المجموعة','播放影单')} <b dir="ltr">{time(c['ids'])}</b></a></div></section>'''
        tail=f'''<a class="next-set" href="{route(nxt['slug'])}"><span>{L('Next collection','المجموعة الجاية','下一组')}</span><strong>{e(L(*nxt['titles']))}</strong>{box(nxt['ids'][0],posters)}</a>'''
        page(c['slug'],label,line,head+group+tail,og=art(k,posters),dark=True,extra=cinema.EXTRA)
def newfilms(lang,posters,route,L,page,brief):
    for k,d in films.items():
        if any(p[1]==k for p in posters):continue
        genre=L(*cinema.GENRES[d['category']])
        name=title(k,lang)
        others=[j for j,o in films.items() if o['category']==d['category'] and j!=k]
        more=''.join(f'''<a class="tile" href="{route(route_name(j,posters))}"><div class="tilepic" data-motion="{j}">{box(j,posters)}</div><div class="tilecap"><h3 dir="auto">{title(j,lang)}</h3><span dir="ltr">{films[j]['duration']}</span></div></a>''' for j in others[:2])
        body=f'''<div class="filmhead"><a href="{route('works')}">{L('All films','كل الأفلام','全部影片')}</a><span>{genre} · <bdi>{d["duration"]}</bdi></span></div>
<div class="ftitle"><h1 dir="auto">{name}</h1><a class="line" href="https://vimeo.com/{k}" target="_blank" rel="noopener">Vimeo</a></div>
<div class="stage"><button class="play" type="button" data-vimeo="{k}" aria-label="{L('Play','شغّل','播放')} {name}">{box(k,posters)}<span class="playcircle"><i></i></span></button></div>
<div class="playhint"><span>{L("Pola Rasmy’s archive","أرشيف بولا رسمي","Pola Rasmy 作品库")} · {L('Uploaded','اترفع سنة','上传于')} {d["year"]}</span><a class="solid" href="{route('contact')}?type={dict(auto='auto',spaces='place',travel='place').get(d['category'],'film')}&amp;ref={route_name(k,posters)}">{L('Use as reference','اختاره كمرجع','以此为参考')} ↗</a></div>
<section class="wrap more"><div class="sectiontitle"><h2>{L('More films','أفلام تانية','更多影片')}</h2><a class="line" href="{route("works")}?genre={d['category']}">{genre}</a></div><div class="tiles">{more}</div></section>'''
        desc=' · '.join([unescape(name),genre,d['duration'],str(d['year']),L('Pola Rasmy’s film archive','أرشيف أفلام بولا رسمي','Pola Rasmy 影片库')])
        page(route_name(k,posters),unescape(name),desc,body,og=art(k,posters))



