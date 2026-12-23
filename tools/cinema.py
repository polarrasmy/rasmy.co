"""Build the film programme as ordinary links, then enhance playback in cinema.js."""
from html import escape
from pathlib import Path
import json
import re
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
PROGRAMME = json.loads((HERE / 'pages/catalog.json').read_text(encoding='utf-8'))
GENRES = {
    'all': ('All films','كل الأفلام','全部'),
    'brands': ('Commercials','إعلانات','广告'),
    'music': ('Music','موسيقى','音乐'),
    'auto': ('Cars','سيارات','汽车'),
    'spaces': ('Architecture','عمارة وعقارات','建筑'),
    'travel': ('Travel','سفر','旅行'),
    'events': ('Events','فعاليات','活动'),
    'people': ('Interviews & BTS','لقاءات وكواليس','访谈与幕后'),
}
# Lead with different colours, subjects and formats. New uploads follow in Vimeo order.
PRIORITY = '1245760961 1075680719 1213769475 894736178 1245761454 1151604931 1151608525 1151604845 908109525 937385349 1086692663 1075681105'.split()
FEATURES = [
    ('894736178','Shkoon', ('Live in concert','حفل غنائي','现场演出')),
    ('1245760961','Fendi', ('Dar Global','دار جلوبال','Dar Global')),
    ('1075680719','Jolion Pro', ('Haval','هافال','哈弗')),
    ('1213769475','Cherry on Top', ('Marassi Pavilion','مراسي بافيليون','Marassi Pavilion')),
    ('1245761454','TRUMP', ('Dar Global','دار جلوبال','Dar Global')),
]
EXTRA = '<link rel="stylesheet" href="/cinema.css?v=1"><script defer src="/cinema.js?v=1"></script>'

def validate(data):
    ids = set()
    for movie in data:
        key = movie['id']
        if not re.fullmatch('[0-9]{6,12}',key) or key in ids:
            raise ValueError('Duplicate or invalid Vimeo id '+key)
        ids.add(key)
        if movie['category'] not in GENRES or movie['category']=='all':
            raise ValueError('Unknown collection for '+key)
        if not all(movie[field].strip() for field in ('title','ar','zh')):
            raise ValueError('Empty title for '+key)
        host = urlsplit(movie.get('thumb',''))
        if host.netloc and not (host.scheme=='https' and host.hostname.endswith('.vimeocdn.com')):
            raise ValueError('Invalid poster URL for '+key)
    if not set(PRIORITY).issubset(ids):
        raise ValueError('A featured film is missing')
validate(PROGRAMME)

def icon(name):
    strokes = {
      'play':'<path fill="currentColor" stroke="none" d="M5 3.8q0-1.7 1.5-.9l15 8.2q1.5.9 0 1.8l-15 8.2q-1.5.8-1.5-.9Z"/>',
      'left':'<path d="M15.5 5 8.5 12l7 7"/>',
      'right':'<path d="M8.5 5 15.5 12l-7 7"/>',
      'down':'<path d="M12 2v19m-8-8 8 8 8-8"/>',
      'search':'<circle cx="10.5" cy="10.5" r="7.45"/><path d="m16 16 5.5 5.5"/>',
      'grid':'<path fill="currentColor" stroke="none" d="M2 2h8.5v8.5H2zM13.5 2H22v8.5h-8.5zM2 13.5h8.5V22H2zM13.5 13.5H22V22h-8.5z"/>',
      'rows':'<path d="M3 5h18M3 12h18M3 19h18"/>',
      'close':'<path d="M4 4l16 16M4 20 20 4"/>',
      'dice':'<rect x="3" y="3" width="18" height="18" rx="4" transform="rotate(-12 12 12)"/><g fill="currentColor" stroke="none"><circle cx="7.4" cy="9" r="1.5"/><circle cx="12" cy="12" r="1.5"/><circle cx="16.6" cy="15" r="1.5"/></g>',
      'share':'<path d="M14 4h7v7M21 4 11 14m8-1v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2h6"/>',
      'copy':'<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M15 5V4a1 1 0 0 0-1-1H4a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h1"/>'
    }
    return f'<svg class="i-{name}" aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{strokes[name]}</svg>'

def render(locale, posters, route, home, playlist=None):
    import motion
    lang = ['en','ar','zh'].index(locale)
    def t(*x): return x[lang]
    def label(cat): return t(*GENRES[cat])
    existing = {video:(route(slug),'/'+img,vertical) for slug,video,img,_,vertical in posters}
    movies = {m['id']:m for m in PROGRAMME}
    keys = PRIORITY + [i for i in movies if i not in PRIORITY]
    if playlist: keys=playlist
    total = len(keys)
    play = t('Play film','شغّل الفيلم','播放影片')
    def source(k):
        if k in existing: return existing[k][1]
        return movies[k].get('thumb','')
    def cover(k, eager=False):
        attr = 'fetchpriority="high"' if eager else 'loading="lazy"'
        src=source(k)
        if not src: raise ValueError('No poster for '+k)
        if src.startswith('https://') and '_295x166' in src:
            attr+=f' data-smaller="{escape(src)}"'
            src=src.replace('_295x166','_640x360')
        return f'<img alt="" src="{escape(src)}" {attr} decoding="async" referrerpolicy="no-referrer">'
    def sid(k): return f'https://vimeo.com/{k}'
    def art(k):
        movie = movies[k]
        heading = escape(movie.get(locale,movie['title']))
        term = escape(' '.join([movie[z] for z in ('title','ar','zh','search')]))
        category = movie['category']
        time = escape(movie.get('duration',''))
        slug,_,port = existing.get(k,('','',False))
        if not slug: slug = route(motion.route_name(k,posters))
        tag = f'<bdi>{heading}</bdi>'
        return f'''<article class="still" data-id="{k}" data-year="{movie['year']}" data-genre="{category}" data-keywords="{term}" data-story="{slug}" data-port="{int(port or movie.get('vertical',False))}">
<a class="cue" href="{sid(k)}" data-film="{k}" aria-label="{play} · {heading}">
<div class="poster" data-motion="{k}"><span class="altfilm" aria-hidden="true">{tag}</span>{cover(k)}<span class="cue-play">{icon('play')}</span><span class="time" dir="ltr">{time}</span></div>
<div class="caption"><h3>{tag}</h3><span class="genre">{label(category)}</span></div><span class="rowtime" dir="ltr">{time}</span></a>{motion.details(k,posters,route,t)}</article>'''
    body = ''
    if home:
        panes,buttons = [],[]
        for j,(k,name,sub) in enumerate(FEATURES):
            time = escape(movies[k].get('duration',''))
            panes.append(f'''<article class="feature f-{j}" {'inert aria-hidden="true"' if j else ''}>
<div class="bleed" data-motion="{k}">{cover(k, j==0)}</div>
<div class="feature-info">
<div class="bill">{label(movies[k]["category"])}<span></span>{t(*sub)}</div>
<h2 dir="ltr"><a href="{route(motion.route_name(k,posters))}">{name}</a></h2>
<a href="{sid(k)}" class="ticket" data-film="{k}" aria-label="{play} · {name}">{icon('play')}{play}<b dir="ltr">{time}</b></a>{motion.details(k,posters,route,t)}
</div></article>''')
            buttons.append(f'''<button class="slide-pick" data-motion="{k}" aria-label="{t("Show","اعرض","查看")} {name}" aria-pressed="{str(j==0).lower()}">{cover(k)}</button>''')
        body = f'''<section class="billboard" aria-label="{t('Featured films','اختياراتنا','精选作品')}"><h1 class="sr">RASMY · {t('Film studio in Egypt and China','استوديو أفلام في مصر والصين','埃及与中国影视工作室')}</h1>
{''.join(panes)}
<div class="programline">{motion.toggle(t)}
<a href="#work" class="jump">{icon("down")}{t("Browse all films","كل الأفلام","浏览全部影片")}</a>
<div class="reel" dir="ltr">
<div class="picks-row">{''.join(buttons)}</div>
<div class="stepper"><button type="button" aria-label="{t('Previous feature','الاختيار السابق','上一部精选影片')}" data-step="-1">{icon('left')}</button><span class="counter"><b>01</b> / {len(FEATURES):02}</span><button type="button" aria-label="{t('Next feature','الاختيار التالي','下一部精选影片')}" data-step="1">{icon('right')}</button></div></div>
</div></section>'''
    h = 'h2' if home else 'h1'
    archiveTitle=t('Film library','مكتبة الأفلام','作品库')
    if playlist: archiveTitle=t('In this collection','أفلام المجموعة','影单影片')
    note=t('From Pola Rasmy’s archive. His role varies by film.','من أرشيف بولا رسمي. دوره بيختلف من فيلم للتاني.','Pola Rasmy 的作品档案。他在每部影片中担任的工作各不相同。')
    buttons = ''.join(f'<button type="button" data-kind="{cat}" aria-pressed="{str(cat=="all").lower()}">{label(cat)}</button>' for cat in GENRES)
    contents = ''.join(art(k) for k in keys)
    search = t('Search films','دوّر على فيلم','搜索影片')
    body += f'''<section id="work" class="programme" aria-labelledby="collection-title" data-front="{int(home)}">
<div class="shelf"><{h} id="collection-title">{archiveTitle}<sup dir="ltr" id="found" aria-live="polite">{total}</sup></{h}>
<div class="tools"><button type="button" class="lucky">{icon('dice')}{t('Surprise me','فاجئني','随机播放')}</button>
<label class="lookup">{icon('search')}<input type="search" id="query" placeholder="{search}" aria-label="{search}" maxlength="96" autocomplete="off"></label>
<div class="mode"><button type="button" data-view="tiles" aria-pressed="true" aria-label="{t('Grid view','صور','网格视图')}">{icon('grid')}</button><button type="button" data-view="list" aria-pressed="false" aria-label="{t('List view','قائمة','列表视图')}">{icon('rows')}</button></div></div></div>
<div class="facets" role="group" aria-label="{t('Categories','التصنيفات','类别')}">{buttons}</div>
<div id="collection">{contents}</div>
<div class="none" hidden><h3>{t('No films found','مفيش أفلام بالبحث ده','未找到影片')}</h3><button type="button" id="reset">{t('Show all films','اعرض كل الأفلام','显示全部影片')}</button></div>
<div class="after-grid"><p>{note}</p><a class="see-all" href="{route("works")}">{t(f'All {total} films','شوف الـ'+str(total)+' فيلم',f'查看全部 {total} 部影片')} {icon("right")}</a><a class="up" href="#work">{t("Back to filters","ارجع للتصنيفات","返回筛选")} {icon('down')}</a></div></section>
<dialog id="cinema" aria-labelledby="film-name"><div class="lounge">
<div class="screen-head"><div><h2 id="film-name" dir="auto"></h2><span id="film-meta"></span></div><button autofocus id="exit" aria-label="{t('Close film','اقفل الفيلم','关闭影片')}">{icon('close')}</button></div>
<div class="projection"></div>
<template id="consent"><button type="button" class="start-player">{icon("play")} {play}</button></template>
<div class="screen-foot">
<div class="options"><a id="external" target="_blank" rel="noopener noreferrer">Vimeo {icon('share')}</a>
<button id="copy-link" data-done="{t("Copied","اتنسخ","已复制")}">{icon('copy')}<span>{t("Copy link","انسخ الرابط","复制链接")}</span></button>
<a id="story">{t("Film page","صفحة الفيلم","影片页面")} {icon("share")}</a></div>
<div class="stepper" dir="ltr"><button data-nav="-1" aria-label="{t('Previous film','الفيلم السابق','上一部')}">{icon("left")}</button><span id="sequence"></span><button data-nav="1" aria-label="{t('Next film','الفيلم التالي','下一部')}">{icon("right")}</button></div></div>
<input class="copymanual" dir="ltr" aria-label="{t('Film link','رابط الفيلم','影片链接')}" readonly hidden>
</div></dialog>'''
    return body.replace('id="work" class="programme"','id="work" class="programme screening-set" data-playlist="1"') if playlist else body
