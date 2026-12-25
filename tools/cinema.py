"""Build the film programme as ordinary links, then enhance playback in cinema.js."""
from html import escape
from pathlib import Path
import json
import re
from urllib.parse import quote, urlsplit

from rates import fee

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
    ('1075680719', 'Jolion Pro', ('Haval', 'هافال', '哈弗')),
    ('1245760961', 'Fendi', ('Dar Global', 'دار جلوبال', 'Dar Global')),
    ('1213769475', 'Cherry on Top', ('Marassi Pavilion', 'مراسي بافيليون', 'Marassi Pavilion')),
    ('894736178', 'Shkoon', ('Live in concert', 'حفل غنائي', '现场演出')),
    ('1245761454', 'TRUMP', ('Dar Global', 'دار جلوبال', 'Dar Global')),
]
# The crop and shade rules in cinema.css (.f-0 to .f-4) belong to a film, not to its place in the order.
SHAPE = {'894736178': 0, '1245760961': 1, '1075680719': 2, '1213769475': 3, '1245761454': 4}
EXTRA = '<link rel="stylesheet" href="/cinema.css?v=2"><script defer src="/cinema.js?v=3"></script>'

# The question a client arrives with, before the archive: pick a subject, see three films of that kind and what a
# first job costs. Films show the subject only; roles vary by film (the note under the library says so).
# (key, contact-form type, label, note, fee code, three films)
PITCH = (
    ('car', 'film', ('A car or a product','عربية أو منتج','汽车或产品'), 'sprint', ('1075680719','1075681105','1151604845')),
    ('place', 'place', ('A property or a destination','عقار أو وجهة','地产或目的地'), 'sprint', ('1245760961','908109525','937385349')),
    ('social', 'social', ('Content every month','محتوى كل شهر','每月内容'), 'monthly', ('1213769475','1151604931','937094458')),
    ('crew', 'services', ('I need a crew in Egypt or China','محتاج فريق في مصر أو الصين','需要埃及或中国的团队'), 'service', ('1151608525','869741265','1151609417')),
)
# Whole sentences, so the message reads like a person wrote it.
SAY = {
    'car': ('Hello Pola, I need a film for a car or a product.','أهلًا يا بولا، محتاج فيلم لعربية أو منتج.','您好 Pola，我需要一支汽车或产品短片。'),
    'place': ('Hello Pola, I need a film for a property or a destination.','أهلًا يا بولا، محتاج فيلم لعقار أو وجهة.','您好 Pola，我需要一支地产或目的地短片。'),
    'social': ('Hello Pola, I need monthly video content.','أهلًا يا بولا، محتاج محتوى فيديو كل شهر.','您好 Pola，我需要每月视频内容。'),
    'crew': ('Hello Pola, I need a crew in Egypt or China.','أهلًا يا بولا، محتاج فريق تصوير في مصر أو الصين.','您好 Pola，我需要埃及或中国的拍摄团队。'),
}
OFFER = {
    'sprint': (('One shoot day up to 10 hours, one location','A 30–45s film and three vertical cutdowns','Colour, sound and licensed music','Target delivery in seven working days, subject to schedule'),
        ('يوم تصوير حتى 10 ساعات في موقع واحد','فيلم من 30 لـ45 ثانية و3 نسخ رأسية','تلوين وصوت وموسيقى مرخّصة','بنستهدف التسليم في 7 أيام عمل حسب الجدول'),
        ('单一场地拍摄一天，最长 10 小时','一支 30–45 秒主片及三支竖版短片','调色、声音及授权音乐','预计 7 个工作日内交付，视档期而定'), ('per project','للمشروع','/ 项目')),
    'monthly': (('One shoot day every month','Six ready-to-post reels','Content plan and scripts','Three-month term'),
        ('يوم تصوير كل شهر','6 ريلز جاهزة للنشر','خطة محتوى وسكريبتات','التعاقد 3 شهور'),
        ('每月拍摄一天','六支可直接发布的短视频','内容策划及脚本','合约期三个月'), ('per month','في الشهر','/ 月')),
    'service': (('Locations and permits','Crew and equipment coordination','Translation','Logistics coordination'),
        ('المواقع والتصاريح','تنسيق الطاقم والمعدات','ترجمة','تنسيق النقل واللوجستيات'),
        ('场地及许可','人员及器材协调','翻译','后勤协调'), ('per day','في اليوم','/ 天')),
}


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
      'left':'<path d="M21 12H3m7.5-7.5L3 12l7.5 7.5"/>',
      'right':'<path d="M3 12h18m-7.5-7.5L21 12l-7.5 7.5"/>',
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

def render(locale, posters, route, home):
    lang = ['en','ar','zh'].index(locale)
    def t(*x): return x[lang]
    def label(cat): return t(*GENRES[cat])
    existing = {video:(route(slug),'/'+img,vertical) for slug,video,img,_,vertical in posters}
    movies = {m['id']:m for m in PROGRAMME}
    keys = PRIORITY + [i for i in movies if i not in PRIORITY]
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
        tag = f'<bdi>{heading}</bdi>'
        return f'''<article class="still" data-id="{k}" data-year="{movie['year']}" data-genre="{category}" data-keywords="{term}" data-story="{slug}" data-port="{int(port or movie.get('vertical',False))}">
<a class="cue" href="{sid(k)}" data-film="{k}" aria-label="{play} · {heading}">
<div class="poster"><span class="altfilm" aria-hidden="true">{tag}</span>{cover(k)}<span class="cue-play">{icon('play')}</span><span class="time" dir="ltr">{time}</span></div>
<div class="caption"><h3>{tag}</h3><span class="genre">{label(category)}</span></div><span class="rowtime" dir="ltr">{time}</span></a></article>'''
    body = ''
    if home:
        panes,buttons = [],[]
        for j,(k,name,_) in enumerate(FEATURES):
            time = escape(movies[k].get('duration',''))
            panes.append(f'''<article class="feature f-{SHAPE[k]}" {'inert aria-hidden="true"' if j else ''}>
<div class="bleed">{cover(k, j==0)}</div>
<div class="feature-info"><a href="{sid(k)}" class="ticket" data-film="{k}" aria-label="{play} · {name}">{icon('play')}<span>{play}</span><bdi>{name}</bdi><b dir="ltr">{time}</b></a>
</div></article>''')
            buttons.append(f'''<button class="slide-pick" aria-label="{t("Show","اعرض","查看")} {name}" aria-pressed="{str(j==0).lower()}">{cover(k)}</button>''')
        body = f'''<section class="billboard" aria-label="{t('Featured films','اختياراتنا','精选作品')}">{''.join(panes)}
<div class="say"><h1>{t('RASMY films cars, places and brands in Egypt and China.','رسمي بيصوّر أفلام للسيارات والأماكن والبراندات في مصر والصين.','RASMY 在埃及与中国拍摄汽车、空间与品牌影片。')}</h1>
<a href="#start" class="start-cta">{t("What are you filming?","عايز تصوّر إيه؟","您想拍什么？")} {icon("down")}</a></div>
<div class="programline">
<div class="reel" dir="ltr">
<div class="picks-row">{''.join(buttons)}</div>
<div class="stepper"><button type="button" aria-label="{t('Previous feature','الاختيار السابق','上一部精选影片')}" data-step="-1">{icon('left')}</button><span class="counter" aria-live="polite"><b>01</b> / {len(FEATURES):02}</span><button type="button" aria-label="{t('Next feature','الاختيار التالي','下一部精选影片')}" data-step="1">{icon('right')}</button></div></div>
</div></section>'''
        radios,panels = [],[]
        for j,(key,kind,name,code,films) in enumerate(PITCH):
            label_ = t(*name)
            lines,unit = OFFER[code][lang],OFFER[code][3][lang]
            starts = t('From ','من ','') if code == 'service' else ''
            tail = ' 起' if code == 'service' and lang == 2 else ''
            first = f'''<strong>{t('First collaboration','أول تعاون','首次合作')} <b dir="ltr">{fee('first')}</b></strong>''' if code == 'sprint' else ''
            note = quote(t(*SAY[key]))
            radios.append(f'''<label><input type="radio" name="pitch" value="{key}" {'checked' if not j else ''}><span>{label_}</span></label>''')
            shots = ''.join(f'''<a class="pitch-cue" href="{sid(k)}" data-film="{k}" aria-label="{play} · {escape(movies[k].get(locale,movies[k]['title']))}"><span class="poster">{cover(k)}<span class="cue-play">{icon('play')}</span><span class="time" dir="ltr">{escape(movies[k].get('duration',''))}</span></span><bdi>{escape(movies[k].get(locale,movies[k]['title']))}</bdi></a>''' for k in films)
            panels.append(f'''<div class="pitch-panel p-{key}"><div class="pitch-films">{shots}<p>{t('Selected work. Pola’s role varies by film. Fees are for new projects.','أعمال مختارة. دور بولا بيختلف من فيلم للتاني، والأسعار للمشروعات الجديدة.','作品选。Pola 在每部影片中担任的工作不同，报价适用于新项目。')}</p></div>
<div class="pitch-offer"><ul>{''.join(f'<li>{x}</li>' for x in lines)}</ul>
<p class="pitch-fee">{starts}<b dir="ltr">{fee(code)}</b>{tail} <span>{unit}</span>{first}</p>
<p class="pitch-extra">{t('Crew, equipment, VAT and travel outside Greater Cairo or Shanghai are extra.','الطاقم والمعدات والضريبة والسفر برّه القاهرة الكبرى أو شنغهاي بيتحسبوا لوحدهم.','人员、器材、增值税及大开罗或上海以外的差旅另计。') if code == 'service' else t('VAT, travel outside Greater Cairo or Shanghai and approved third-party costs are extra.','الضريبة والسفر برّه القاهرة الكبرى أو شنغهاي وأي تكلفة خارجية متفق عليها بيتحسبوا لوحدهم.','增值税、大开罗或上海以外的差旅及经确认的第三方费用另计。')}</p>
<div class="pitch-go"><a class="solid" href="{route('contact')}?type={kind}">{t('Send your brief','ابعت تفاصيل مشروعك','提交项目需求')}</a><a class="line" href="https://wa.me/201222207815?text={note}" target="_blank" rel="noopener noreferrer">{t('Ask on WhatsApp','اسأل على واتساب','WhatsApp 咨询')}</a></div></div></div>''')
        body += f'''<section class="pitch" id="start"><fieldset><legend>{t('What are you filming?','عايز تصوّر إيه؟','您想拍什么？')}</legend><div class="pitch-picks">{''.join(radios)}</div>
{''.join(panels)}</fieldset><p class="pitch-note">{t('Indicative fees in USD. A written estimate confirms the scope, schedule and external costs.','أسعار استرشادية بالدولار. عرض السعر المكتوب بيأكد نطاق الشغل والمواعيد والتكاليف الخارجية.','美元参考价。具体范围、档期及外部费用以书面报价为准。')} <a href="{route('rates')}">{t('All fees and terms','كل الأسعار والشروط','全部报价与条款')}</a></p></section>'''
    h = 'h2' if home else 'h1'
    archiveTitle=t('Film library','مكتبة الأفلام','作品库')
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
<a id="story">{t("Film notes","عن الفيلم","影片介绍")} {icon("share")}</a></div>
<div class="stepper" dir="ltr"><button data-nav="-1" aria-label="{t('Previous film','الفيلم السابق','上一部')}">{icon("left")}</button><span id="sequence"></span><button data-nav="1" aria-label="{t('Next film','الفيلم التالي','下一部')}">{icon("right")}</button></div></div>
<input class="copymanual" dir="ltr" aria-label="{t('Film link','رابط الفيلم','影片链接')}" readonly hidden>
</div></dialog>'''
    return body
