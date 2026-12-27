"""Breakdowns, vehicle page, pricing, agencies and guides. Called once per locale by build.py.

Every number on these pages is either measured from the clips in this repo
(tools/pages/light.json, average luma per frame) or carries its source link.
No RASMY price is published here: the owner sets those.
"""
from html import escape
from pathlib import Path
import json
import re

LIGHT = json.loads((Path(__file__).parent / 'pages' / 'light.json').read_text())
CSS = '<link rel="stylesheet" href="/making.css">'
JS = '<script defer src="/making.js"></script>'
CHECKED = ('27 December 2026', '27 ديسمبر 2026', '2026 年 12 月 27 日')
SRC = {
    'egypt': 'https://aelaany.com/ar/blog/video-ad-cost-egypt/',
    'saudi': 'https://fastdigital.pages.dev/blog/video-production-cost-saudi-arabia/',
    'cgi': 'https://highendvfx.com/cgi-video-cost/',
    'gwm': 'https://cloud.google.com/customers/gwm',
    'vw': 'https://aws.amazon.com/blogs/machine-learning/reimagine-marketing-at-volkswagen-group-with-generative-ai',
}
GUIDES = ('guide-car-ad-cost', 'guide-shoot-cgi-ai', 'guide-30-second-car-film')


def eastern(text):
    """Arabic-Indic digits in Arabic copy. Leaves tags and Latin model names alone."""
    table = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
    parts = re.split(r'(<[^>]+>)', text)
    for i, part in enumerate(parts):
        if not part.startswith('<'):
            parts[i] = re.sub(r'(?<![A-Za-z\d])\d[\d,.]*(?![A-Za-z\d])',
                              lambda m: m.group().translate(table).replace(',', '٬') if len(m.group()) > 1 else m.group().translate(table), part)
    return ''.join(parts)


def N(b, n):
    return b.L(str(n), eastern(str(n)), str(n))


def T(b, en, ar, zh):
    return b.L(en, eastern(ar), zh)


def guide_titles(b):
    L = lambda *x: T(b, *x)
    return {
        'guide-car-ad-cost': (
            L('What does a car commercial cost in Egypt?', 'إعلان العربية بيتكلف كام في مصر؟', '在埃及拍一支汽车广告要多少钱？'),
            L('The published prices we could find, what moves a quote up or down, and what to ask for in writing.',
              'الأسعار المنشورة اللي قدرنا نوصل لها، وإيه اللي بيرفع العرض أو بينزّله، وتطلب إيه مكتوب.',
              '我们能查到的公开价格、影响报价的因素，以及应当写进合同的内容。')),
        'guide-shoot-cgi-ai': (
            L('Shoot it, build it in 3D or use AI?', 'تصوير ولا 3D ولا ذكاء اصطناعي؟', '实拍、三维还是 AI？'),
            L('Three ways to put a vehicle on screen, and which shots each one suits.',
              'تلات طرق تعرض بيها عربية، وكل طريقة تنفع لأنهي لقطات.',
              '呈现车辆的三种方式，以及各自适合的镜头。')),
        'guide-30-second-car-film': (
            L('How a 30-second car film is made', 'فيلم عربية 30 ثانية بيتعمل إزاي', '30 秒汽车短片是怎样制作的'),
            L('750 frames, from the first sentence of the brief to the last file you download.',
              '750 كادر، من أول جملة في الطلب لحد آخر ملف بتستلمه.',
              '750 帧画面，从需求的第一句话到最后一个交付文件。')),
    }


def render(b):
    import group
    L = lambda *x: T(b, *x)
    R = b.route
    home = 'https://rasmy.co'
    titles = guide_titles(b)
    checked = L(*CHECKED)

    # Search titles and descriptions where the visible heading is too short to stand alone.
    seo = {
        'breakdowns': (L('Film breakdowns, shot by shot', 'تحليل أفلامنا لقطة بلقطة', '影片逐镜头解析'),
                       L('Move through HAVAL, Morshedy and King Long clips frame by frame. See the brightness graph, the cut points and how an AI vehicle is checked.', 'اتحرك في لقطات HAVAL والمرشدي وكينج لونج كادر كادر. شوف رسم الإضاءة وأماكن القطع وإزاي بنراجع عربية معمولة بالذكاء الاصطناعي.', '逐帧浏览哈弗、Morshedy 和金龙片段，查看亮度曲线、剪辑点，以及如何检查 AI 生成的车辆。')),
        'pricing': (L('Video production pricing in Egypt', 'تسعير إنتاج الفيديو في مصر', '埃及视频制作报价方式'),
                    L('How RASMY quotes films, websites and social content: by project, month or day. Six things that change the price and what every quote states.', 'إزاي رسمي بتسعّر الأفلام والمواقع والسوشيال: بالمشروع أو بالشهر أو باليوم. ستة حاجات بتغيّر السعر، وإيه المكتوب في كل عرض.', 'RASMY 如何为影片、网站和社交内容报价：按项目、按月或按天。影响价格的六个因素，以及每份报价包含的内容。')),
        'guides': (L('Car commercial guides: cost, CGI and AI', 'أدلة إعلانات العربيات: التكلفة والـCGI والذكاء الاصطناعي', '汽车广告指南：费用、CGI 与 AI'),
                   L('Three guides for car and van marketers in Egypt: what a commercial costs, when to shoot or use CGI or AI, and how 30 seconds are made.', 'تلات أدلة لتسويق العربيات في مصر: الإعلان بيتكلف كام، وإمتى تصوّر أو تستخدم CGI أو ذكاء اصطناعي، والـ30 ثانية بتتعمل إزاي.', '面向埃及汽车营销的三份指南：广告费用，何时选择实拍、CGI 或 AI，以及 30 秒短片的制作过程。')),
        'guide-shoot-cgi-ai': (L('Car films: shoot, CGI or AI?', 'إعلان العربية: تصوير ولا CGI ولا ذكاء اصطناعي؟', '汽车影片：实拍、CGI 还是 AI？'),
                               L('Compare filming, 3D and AI for cars, vans and buses: what each needs, the main risk, and the shots it suits.', 'مقارنة بين التصوير والـ3D والذكاء الاصطناعي للملاكي والفان والأتوبيس: كل طريقة محتاجة إيه، وأكبر خطر فيها، وتنفع لأنهي لقطات.', '比较轿车、厢式车和客车的实拍、三维与 AI：各自所需资料、主要风险以及适合的镜头。')),
    }

    # ---- small parts -------------------------------------------------------
    def out(key, text):
        return f'<a class="in" href="{SRC[key]}" target="_blank" rel="noopener">{text}</a>'

    def to(name, text, tail=''):
        return f'<a class="in" href="{R(name)}{tail}">{text}</a>'

    def ld(*items):
        return ''.join('<script type="application/ld+json">' + json.dumps(i, ensure_ascii=False) + '</script>' for i in items)

    def crumbs(trail):
        items = [{'@type': 'ListItem', 'position': n, 'name': re.sub('<[^>]+>', '', t), 'item': home + R(k)}
                 for n, (k, t) in enumerate(trail, 1)]
        return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}

    def path(trail):
        return ('<nav class="mk-path" aria-label="' + L('Breadcrumb', 'مسار الصفحة', '页面路径') + '">'
                + '<span aria-hidden="true">/</span>'.join(f'<a href="{R(k)}">{t}</a>' for k, t in trail) + '</nav>')

    def head(trail, title, lead):
        return f'{path(trail)}<header class="mk-title"><h1>{title}</h1><p>{lead}</p></header>'

    def rows(items):
        return '<div class="mk-rows">' + ''.join(f'<div><h3>{t}</h3><p>{c}</p></div>' for t, c in items) + '</div>'

    def two(title, *paras):
        return f'<section class="mk-sec mk-two"><h2>{title}</h2><div>' + ''.join(f'<p>{p}</p>' for p in paras) + '</div></section>'

    def sec(title, inner):
        return f'<section class="mk-sec mk-two"><h2>{title}</h2><div>{inner}</div></section>'

    def table(caption, heads, data):
        th = ''.join(f'<th scope="col">{h}</th>' for h in heads)
        body = ''.join('<tr><th scope="row">' + r[0] + '</th>'
                       + ''.join(f'<td data-l="{escape(re.sub("<[^>]+>", "", h))}">{c}</td>' for h, c in zip(heads[1:], r[1:])) + '</tr>'
                       for r in data)
        return (f'<div class="mk-scroll" tabindex="0" role="region" aria-label="{escape(caption)}"><table><thead><tr>{th}</tr></thead>'
                f'<tbody>{body}</tbody></table></div>')

    def faq(items):
        shown = '<div class="mk-faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'
        plain = lambda s: re.sub('<[^>]+>', '', s)
        data = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in items]}
        return shown, data

    def end(cta, query, *links):
        extra = ''.join(f'<a href="{R(k)}">{t}</a>' for k, t in links)
        return f'<div class="mk-end"><a class="mk-cta" href="{R("contact")}?{query}">{cta}</a>{extra}</div>'

    def page(name, title, desc, body, og, data=(), js=False):
        title, desc = seo.get(name, (title, desc))
        trailing = CSS + (JS if js else '') + ld(*data)
        b.page(name, title, re.sub('<[^>]+>', '', desc), f'<article class="mk mk-{name}"><div class="mk-wrap">{body}</div></article>', og, extra=trailing)

    def loop(name, poster):
        return (f'<video class="gr-loop" muted playsinline loop preload="none" poster="/{poster}" '
                f'data-file="/{name}.mp4" aria-hidden="true"></video>')

    # ---- the shot reader ---------------------------------------------------
    def reader(clip, poster, shots, note, start=0, cross=False):
        y = LIGHT[clip]
        n = len(y)
        pts = [(i / (n - 1) * 1000, 100 - v) for i, v in enumerate(y)]
        line = ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts)
        cuts = ''.join(f'<path class="cut" d="M{f / (n - 1) * 1000:.1f} 0V100"/>' for f, _, _ in shots[1:])
        ends = [s[0] for s in shots[1:]] + [n]
        buttons = ''.join(f'<button type="button" style="--n:{e - s[0]}" aria-pressed="false" aria-label="{escape(s[1])}, {e - s[0]} {L("frames", "كادر", "帧")}">{N(b, e - s[0])}'
                          f'<span> {L("frames", "كادر", "帧")}</span></button>' for s, e in zip(shots, ends))
        cur = max(i for i, s in enumerate(shots) if s[0] <= start)
        data = json.dumps({'fps': 25, 'y': y, 's': shots, 'start': start}, ensure_ascii=False).replace('</', '<\\/')
        return f'''<div class="mk-reader-box"><div class="mk-reader">
          <div class="mk-screen"><img src="/{poster}" alt="" width="1280" height="720"><video muted playsinline preload="none" data-src="/scrub-{clip}.mp4" aria-hidden="true"></video>{'<i class="mk-cross" aria-hidden="true"></i>' if cross else ''}</div>
          <div class="mk-side"><div class="mk-now" aria-live="polite"><h3>{shots[cur][1]}</h3><p>{shots[cur][2]}</p></div>
          <dl class="mk-dials"><div><dt>{L("Frame", "الكادر", "帧")}</dt><dd dir="ltr"><span data-f>{N(b, start + 1)}</span><small> / {N(b, n)}</small></dd></div>
          <div><dt>{L("Time", "الوقت", "时间")}</dt><dd dir="ltr" data-t>{N(b, f"{start // 25:02d}")}:{N(b, f"{start % 25:02d}")}</dd></div>
          <div><dt>{L("Brightness", "شدة النور", "亮度")}</dt><dd dir="ltr"><span data-y>{N(b, round(y[start]))}</span><small>%</small></dd></div></dl></div></div>
          <div class="mk-graph" style="--at:{start / (n - 1) * 100:.2f}%"><svg viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><path class="fill" d="M0 100L{line.replace(' ', 'L')}L1000 100Z"/>{cuts}<polyline class="trace" points="{line}"/></svg>
          <i class="mk-head" aria-hidden="true"></i><input type="range" min="0" max="{n - 1}" value="{start}" disabled aria-label="{L("Move through the clip frame by frame", "اتحرك في اللقطة كادر كادر", "逐帧浏览片段")}"></div>
          <div class="mk-shots">{buttons}</div>
          <div class="mk-tools"><p class="mk-note">{note}</p><button class="mk-btn" type="button" hidden data-play="{L("Play the clip", "شغّل اللقطة", "播放片段")}" data-stop="{L("Pause", "وقّف", "暂停")}">{L("Play the clip", "شغّل اللقطة", "播放片段")}</button></div>
          <script type="application/json">{data}</script></div>'''

    measured = L('Drag the orange line, or use the arrow keys. The graph is the average brightness of every frame in this website clip, measured at 25 frames a second.',
                 'اسحب الخط البرتقالي أو استخدم أسهم الكيبورد. الرسم بيوضّح متوسط شدة النور في كل كادر من نسخة الموقع، على 25 كادر في الثانية.',
                 '拖动橙色线，或使用键盘方向键。曲线是本站片段每一帧的平均亮度，按每秒 25 帧测量。')
    bd = L('How it’s made', 'إزاي اتعملت', '制作解析')
    first = ('breakdowns', bd)

    # ======================================================================
    # Breakdowns
    # ======================================================================
    cards = [
        ('breakdown-light-cut', 'match', 'beam.jpg',
         L('A headlamp becomes a stage light', 'فانوس عربية بقى كشّاف مسرح', '车灯变成舞台灯'),
         L('91% bright to 34% in one frame, with the light in the same place on both sides of the cut.',
           'النور نزل من 91% لـ34% في كادر واحد، وهو في نفس المكان قبل القطع وبعده.',
           '一帧之间亮度从 91% 降到 34%，剪辑点前后光点位置相同。')),
        ('breakdown-haval', 'haval', 'blue.jpg',
         L('HAVAL Jolion Pro in five shots', 'HAVAL Jolion Pro في 5 لقطات', '哈弗 Jolion Pro 的五个镜头'),
         L('Six seconds of a studio film, shot by shot.', '6 ثواني من فيلم الاستوديو، لقطة لقطة.', '六秒棚拍短片，逐个镜头来看。')),
        ('breakdown-morshedy', 'morshedy', 'gold.jpg',
         L('Morshedy Group, from the roof to a smile', 'مجموعة المرشدي، من فوق المبنى لابتسامة', 'Morshedy Group：从屋顶到笑容'),
         L('Six shots from a live event at night.', '6 لقطات من حفل حي بالليل.', '一场夜间活动的六个镜头。')),
        ('breakdown-ai-vehicle', 'king', 'ai-check-3.jpg',
         L('Checking a van that AI drew', 'مراجعة عربية رسمها الذكاء الاصطناعي', '检查 AI 生成的车辆'),
         L('Lamp, door, wheel, bumper. We look at each part before the whole frame.',
           'فانوس وباب وعجلة واكصدام. بنراجع كل جزء لوحده قبل الكادر كله.',
           '车灯、车门、车轮、保险杠。先逐个部件检查，再看整幅画面。')),
    ]
    lead = L('Four short clips, opened up. Move through them one frame at a time and see where the cut falls.',
             'أربع لقطات قصيرة مفتوحة قدامك. اتحرك فيهم كادر كادر وشوف القطع حصل فين.',
             '拆开四段短片。逐帧浏览，看看剪辑点在哪里。')
    grid = ''.join(f'<a href="{R(s)}"{" class=lead" if not i else ""}><figure>{loop(v, p)}</figure><div><h2>{t}</h2><p>{c}</p></div></a>'
                   for i, (s, v, p, t, c) in enumerate(cards))
    page('breakdowns', bd, lead,
         head([('projects', L('Work', 'المشاريع', '案例'))], bd, lead) + f'<div class="mk-cards mk-three">{grid}</div>'
         + end(L('Plan a film', 'ابدأ فيلمك', '策划影片'), 'type=film&amp;ref=breakdowns', ('guides', L('Read the guides', 'اقرأ الأدلة', '阅读指南'))),
         'beam.jpg', [crumbs([('projects', L('Work', 'المشاريع', '案例')), first])])

    def article(name, title, desc, img):
        return {'@context': 'https://schema.org', '@type': 'Article', 'headline': title, 'description': re.sub('<[^>]+>', '', desc),
                'image': home + '/' + img, 'inLanguage': b.L('en', 'ar', 'zh-Hans'), 'datePublished': '2026-12-27', 'dateModified': '2026-12-27',
                'mainEntityOfPage': home + R(name), 'author': {'@type': 'Person', 'name': 'Pola Rasmy', 'url': home + R('about')},
                'publisher': {'@type': 'Organization', 'name': 'RASMY Group', 'url': home + '/'}}

    # 1 light cut
    s, _, _, title, _ = cards[0]
    lead = L('One shot was filmed in a studio, the other above a crowd at night. The cut between them works because the light doesn’t move.',
             'لقطة متصورة في استوديو والتانية من فوق جمهور بالليل. القطع بينهم ماشي لأن النور ثابت مكانه.',
             '一个镜头在摄影棚拍摄，另一个在夜晚的人群上空。剪辑成立，是因为光的位置没有变。')
    shots = [[0, L('HAVAL headlamp', 'فانوس HAVAL', '哈弗车灯'),
              L('The flare grows for 33 frames until it covers most of the lamp. The screen reaches 91% brightness.', 'الوهج بيكبر على مدار 33 كادر لحد ما يغطي أغلب الفانوس. نور الشاشة بيوصل 91%.', '光晕在 33 帧里不断扩大，盖住大半个车灯，画面亮度达到 91%。')],
             [33, L('Morshedy stage light', 'كشّاف مسرح المرشدي', 'Morshedy 舞台灯'),
              L('The next frame is a night shot at 34%. Your eye is already on the lamp, so it finds the stage first.', 'الكادر اللي بعده لقطة ليل بنسبة 34%. عينك أصلًا على النور، فأول حاجة بتشوفها المسرح.', '下一帧是亮度 34% 的夜景。视线已经停在光点上，最先看到的就是舞台。')]]
    body = head([('projects', L('Work', 'المشاريع', '案例')), first], title, lead)
    body += reader('match', 'cut-frame.jpg', shots, measured, 30, True)
    body += '<section class="mk-sec"><div class="mk-figures">' + ''.join(f'<div><b><span class="mk-num">{n}</span></b><p>{t}</p></div>' for n, t in [
        (L('91% → 34%', 'من 91% لـ34%', '91% → 34%'), L('Average brightness on either side of the cut. It is the biggest jump in the clip.', 'متوسط النور قبل القطع وبعده. دي أكبر قفزة في اللقطة كلها.', '剪辑点前后的平均亮度，是整段中最大的一次跳变。')),
        (L('about 50%', 'حوالي 50%', '约 50%'), L('Horizontal position of the light, in both frames.', 'مكان النور بالعرض في الكادرين.', '两帧中光点的水平位置。')),
        (L('about 1%', 'حوالي 1%', '约 1%'), L('How far the light shifts vertically, as a share of the frame height.', 'مقدار حركة النور لفوق، من ارتفاع الكادر.', '光点垂直移动的幅度，按画面高度计算。'))]) + '</div></section>'
    body += two(L('Lining up the two frames', 'إزاي الكادرين ركبوا على بعض', '让两帧对齐'),
                L('Both lights are round, white and flaring, so the eye accepts one for the other. The stage light comes from an aerial shot of the Morshedy event.',
                  'النورين مدوّرين وبيض وفيهم وهج، فالعين بتقبل واحد مكان التاني. كشّاف المسرح من لقطة جوية لحفل المرشدي.',
                  '两处光都是圆形、白色并带有光晕，视线会把它们当作同一盏灯。舞台灯来自 Morshedy 活动的航拍镜头。'),
                L('Then came the crop. The vertical HAVAL frame and the wide event frame were each cut down until the two lamps sat on the same point. The thin lines on the clip above mark that point.',
                  'بعدها قصّينا الكادر: لقطة HAVAL الرأسية ولقطة الحفل العريضة اتقصوا لحد ما النورين بقوا على نفس النقطة. الخطوط الرفيعة على اللقطة فوق بتوضّح النقطة دي.',
                  '接着是裁切。竖幅的哈弗画面和宽幅的活动画面分别裁到两盏灯落在同一点上。上方画面中的细线标出了这个位置。'),
                L('Put the lamps 10% apart and the eye has to go looking. You would notice the edit.',
                  'لو بعّدنا النورين عن بعض 10% العين هتدوّر على النور، وهتاخد بالك من القطع.',
                  '如果两盏灯相差 10%，视线就要重新寻找，观众会察觉到剪辑。'))
    body += two(L('Credits', 'مين عمل إيه', '制作信息'), group.credit(b.L) + ' ' + L('That applies to both films. The cut between them was made for this website.', 'الكلام ده على الفيلمين. القطع بينهم اتعمل لموقع رسمي.', '两部影片均是如此。它们之间的剪辑是为本网站制作的。'))
    body += end(L('Plan a film', 'ابدأ فيلمك', '策划影片'), f'type=film&amp;ref={s}', ('breakdown-haval', cards[1][3]), ('case-morshedy', L('Morshedy case', 'مشروع المرشدي', 'Morshedy 案例')))
    page(s, title, lead, body, 'beam.jpg', [article(s, title, lead, 'beam.jpg'), crumbs([first, (s, title)])], True)

    # 2 HAVAL
    s, _, _, title, _ = cards[1]
    lead = L('The full film runs seventeen seconds, upright, for phones. This six-second excerpt holds five of its shots.',
             'الفيلم الكامل 17 ثانية، بالطول، للموبايل. الجزء ده 6 ثواني وفيه 5 لقطات منه.',
             '完整影片为 17 秒竖屏。这段六秒节选包含其中五个镜头。')
    shots = [
        [0, L('The whole front', 'الوش كله', '完整车头'), L('Three-quarter angle. Grille, plate and side are readable before anything gets close.', 'زاوية تلات أرباع. الشبكة واللوحة والجنب واضحين قبل ما نقرّب من أي حاجة.', '斜前方视角。在推近之前，先看清格栅、车牌和侧面。')],
        [33, L('The headlamp', 'الفانوس', '前灯'), L('Brightness climbs from 54% to 91% in 34 frames, until the flare covers most of the lamp.', 'النور بيطلع من 54% لـ91% في 34 كادر، لحد ما الوهج يغطي أغلب الفانوس.', '亮度在 34 帧内从 54% 升到 91%，光晕盖住了大半个车灯。')],
        [67, L('The dial', 'العداد', '仪表'), L('Down to 15%. After the flare the cabin feels dark, and the red dial stands out.', 'النور نزل لـ15%. بعد الوهج الكابينة بتبان ضلمة، والعداد الأحمر بيظهر على طول.', '亮度降到 15%。强光之后车内显得很暗，红色表盘格外醒目。')],
        [95, L('Inside the rear lamp', 'جوه الفانوس الخلفي', '尾灯内部'), L('A strip of amber fills the frame. You can’t tell what it is yet.', 'خط كهرماني مالي الكادر. لسه مش باين ده إيه.', '一条琥珀色光带占满画面，还看不出是什么。')],
        [125, L('The back', 'ضهر العربية', '车尾'), L('Cut wide, and the strip turns out to be the rear lamp.', 'قطع على لقطة أوسع، والخط بيطلع الفانوس الخلفي.', '切到更宽的画面，原来那条光带是尾灯。')],
    ]
    body = head([('projects', L('Work', 'المشاريع', '案例')), first], title, lead) + reader('haval', 'blue.jpg', shots, measured)
    body += two(L('32 frames a shot', '32 كادر للقطة', '每个镜头 32 帧'),
                L('The five shots last 33, 34, 28, 30 and 34 frames, so each gets a little over a second. That is long enough to recognise a part and too short to get used to it.',
                  'الخمس لقطات طولهم 33 و34 و28 و30 و34 كادر، يعني كل لقطة ثانية وشوية. وقت يكفي تعرف الجزء ده إيه، ومش كفاية تزهق منه.',
                  '五个镜头分别为 33、34、28、30 和 34 帧，每个一秒多一点。足够认出部件，又不至于看腻。'),
                L('For this excerpt we put the brightest shot right before the darkest one. You can see the drop in the graph.',
                  'في الجزء ده حطينا أنور لقطة قبل أضلم لقطة على طول. النزلة باينة في الرسم.',
                  '在这段节选中，我们把最亮的镜头放在最暗的镜头之前，曲线上能看到骤降。'))
    body += sec(L('What you can see in the studio shots', 'اللي باين في لقطات الاستوديو', '从棚拍镜头中能看到什么'), rows([
        (L('One warm wall', 'حيطة واحدة دافية', '一面暖色背景'), L('The car is dark blue. A peach backdrop separates its roofline without a rim light on every edge.', 'العربية لونها أزرق غامق. الخلفية الخوخي بتفصل خط السقف من غير ما نحتاج إضاءة على كل حافة.', '车身是深蓝色。蜜桃色背景能勾勒出车顶线条，无需给每条边打轮廓光。')),
        (L('Lamps on camera', 'الفوانيس في الكادر', '车灯入镜'), L('The headlamp is a light source inside the shot, and it is allowed to burn out to white. That white frame is where the next cut can hide.', 'الفانوس مصدر نور جوه اللقطة، وسايبينه يحرق لحد الأبيض. الكادر الأبيض ده هو المكان اللي القطع يستخبى فيه.', '前灯是画面内的光源，任由它过曝到纯白。这一帧白色正好可以藏住下一个剪辑点。')),
        (L('Upright from the start', 'بالطول من الأول', '一开始就是竖屏'), L('It was framed 1080 by 1920. The wide version on this page is a crop, which is why you see parts of the car more than the whole.', 'متصوّر 1080 في 1920. النسخة العريضة هنا مقصوصة منه، عشان كده بتشوف أجزاء أكتر من العربية كلها.', '按 1080×1920 构图拍摄。本页的横幅版本是裁切而来，所以看到的多是局部。')),
    ]))
    body += two(L('Credits', 'مين عمل إيه', '制作信息'), group.credit(b.L))
    body += end(L('Plan a car film', 'ابدأ فيلم عربيتك', '策划汽车影片'), f'type=auto&amp;ref={s}', ('jolion', L('Watch the full film', 'شوف الفيلم كامل', '观看完整影片')), ('automotive', L('Films for vehicles', 'أفلام العربيات', '车辆影片')))
    page(s, title, lead, body, 'blue.jpg', [article(s, title, lead, 'blue.jpg'), crumbs([first, (s, title)])], True)

    # 3 Morshedy
    s, _, _, title, _ = cards[2]
    shots = [
        [0, L('The building', 'المبنى', '建筑'), L('Only 11% bright. A few warm triangles tell you how large the place is.', 'نور بنسبة 11% بس. كام مثلث دافي بيعرّفك المكان كبير قد إيه.', '亮度只有 11%。几个暖色三角形就交代了场地的规模。')],
        [26, L('The arch', 'البوابة', '拱门'), L('Down on the ground, looking up through a white arch.', 'نزلنا على الأرض، والكاميرا باصة لفوق من بوابة بيضا.', '回到地面，镜头穿过白色拱门向上仰拍。')],
        [45, L('The guests', 'الضيوف', '来宾'), L('Same white, closer. Four people walk towards us.', 'نفس الأبيض، بس أقرب. أربعة ماشيين ناحيتنا.', '同样的白色，更近一些。四个人向我们走来。')],
        [66, L('The stage', 'المسرح', '舞台'), L('Back up in the air. This is the longest shot, at 41 frames.', 'رجعنا فوق. دي أطول لقطة، 41 كادر.', '再次升到空中。这是最长的镜头，共 41 帧。')],
        [107, L('A smile', 'ابتسامة', '一个笑容'), L('Sixteen frames, about two thirds of a second.', '16 كادر، حوالي تلتين ثانية.', '16 帧，约三分之二秒。')],
        [123, L('The drummer', 'الطبّال', '鼓手'), L('Out on the beat.', 'خرجنا مع الإيقاع.', '随着鼓点结束。')],
    ]
    lead = L('Six shots, from the air above the building to one face in the crowd. The excerpt runs five and a half seconds.',
             '6 لقطات، من فوق المبنى لوش واحد وسط الجمهور. الجزء كله خمس ثواني ونص.',
             '六个镜头，从建筑上空的航拍到人群中的一张脸。节选共五秒半。')
    body = head([('projects', L('Work', 'المشاريع', '案例')), first], title, lead) + reader('morshedy', 'gold.jpg', shots, measured)
    body += two(L('Far, near, far, near', 'بعيد وقريب، وبعيد وقريب', '远、近、远、近'),
                L('We cut this excerpt for the website. It goes up twice to show the size of the night, and comes down twice to show who was there. Aerials alone would feel empty.',
                  'الجزء ده قصّيناه للموقع. بيطلع فوق مرتين عشان تشوف حجم الليلة، وبينزل مرتين عشان تشوف مين كان موجود. اللقطات الجوية لوحدها هتبان فاضية.',
                  '这段节选是为本网站剪辑的：两次升空展现场面，两次落下展现在场的人。只有航拍会显得空。'),
                L('The graph shows the same pattern in light: dark roof, white arch, then the beam at frame 66.',
                  'نفس الحكاية باينة في رسم النور: سطح ضلمة، بوابة بيضا، وبعدها الكشّاف عند الكادر 66.',
                  '亮度曲线也是同样的节奏：暗的屋顶、白色拱门，然后是第 66 帧的光束。'))
    body += sec(L('For your own event', 'لو عندك حدث', '如果您有活动要拍'), rows([
        (L('Send the running order', 'ابعت جدول الليلة', '提供流程表'), L('We mark the three or four moments that happen once and put a camera on each.', 'بنعلّم على التلات أو الأربع لحظات اللي بتحصل مرة واحدة، ونحط كاميرا على كل واحدة.', '标出只发生一次的三四个时刻，每个时刻安排一台摄影机。')),
        (L('Ask about the drone early', 'اسأل عن الدرون بدري', '尽早确认航拍'), L('Aerial shots depend on permits and the venue. If they fall through, we need a high position on the ground instead.', 'التصوير الجوي مرتبط بالتصاريح والمكان. لو ما تمّش، محتاجين مكان عالي على الأرض بداله.', '航拍取决于许可和场地。如果无法进行，就需要一个地面高位。')),
    ]))
    body += two(L('Credits', 'مين عمل إيه', '制作信息'), group.credit(b.L))
    body += end(L('Plan an event film', 'ابدأ فيلم الحدث', '策划活动影片'), f'type=film&amp;ref={s}', ('morshedy', L('Watch the full film', 'شوف الفيلم كامل', '观看完整影片')), ('breakdown-light-cut', cards[0][3]))
    page(s, title, lead, body, 'gold.jpg', [article(s, title, lead, 'gold.jpg'), crumbs([first, (s, title)])], True)

    # 4 AI vehicle
    s, _, _, title, _ = cards[3]
    lead = L('This lighting study for King Long Egypt was generated with AI. A buyer will compare it with the van in the showroom, so we check it part by part.',
             'تجربة الإضاءة دي لكينج لونج مصر معمولة بالذكاء الاصطناعي. المشتري هيقارنها بالعربية في المعرض، فبنراجعها جزء جزء.',
             '这段金龙埃及的灯光测试由 AI 生成。买家会拿它与展厅里的实车比较，所以我们逐个部件检查。')
    parts = [
        (1, L('Lamp', 'الفانوس', '车灯'), L('Count the reflectors and follow the outline of the lens. AI tends to invent detail inside a lamp because it looks convincing when lit.', 'بنعدّ العواكس وبنمشي على حدود الزجاج. الذكاء الاصطناعي بيألّف تفاصيل جوه الفانوس لأنها بتبان مقنعة والنور شغال.', '数反光杯，核对灯罩轮廓。灯亮时看起来逼真，AI 常会在灯内编造细节。')),
        (2, L('Door and stripes', 'الباب والخطوط', '车门与彩条'), L('Follow the stripes across the door gap. They should line up on both sides.', 'امشي مع الخطوط عند فاصل الباب. لازم تكمّل مظبوط على الناحيتين.', '沿着彩条看过门缝，两侧应当对齐。')),
        (3, L('Wheels and floor', 'العجل والأرض', '车轮与地面'), L('The tyre has to touch the floor, and the reflection has to meet it. If there is a gap, the van floats.', 'العجلة لازم تلمس الأرض وانعكاسها يبدأ من نفس النقطة. لو فيه فراغ، العربية هتبان طايرة.', '轮胎必须接触地面，倒影也要与之相连。有空隙，车就像飘着。')),
        (4, L('Bumper and plate', 'الاكصدام ومكان اللوحة', '保险杠与车牌位'), L('The plate bracket is the part of this frame to question. Badges, plates and lettering are compared with a photograph of the real vehicle, and replaced if they differ.', 'مكان اللوحة هو اللي محتاج شك في الكادر ده. الشعار واللوحة والكتابة بنقارنهم بصورة للعربية الحقيقية، ولو مختلفين بنبدّلهم.', '这一帧最值得怀疑的是车牌支架。车标、车牌和文字都要与实车照片对照，不一致就替换。')),
    ]
    body = head([('projects', L('Work', 'المشاريع', '案例')), first], title, lead)
    body += '<div class="mk-check">' + ''.join(f'<figure><img src="/ai-check-{n}.jpg" alt="{escape(t)}" width="832" height="468" {"fetchpriority=high" if n == 1 else "loading=lazy"} decoding="async"><figcaption><h3>{t}</h3><p>{c}</p></figcaption></figure>' for n, t, c in parts) + '</div>'
    body += two(L('Why we check part by part', 'ليه بنراجع بالجزء؟', '为什么按部件检查'),
                L(f'Volkswagen Group and AWS published a similar approach for marketing images. Their system finds each component, then scores it against a reference photo from 1 to 5. {out("vw", "Read how they do it")}.',
                  f'مجموعة فولكس فاجن وAWS نشروا طريقة شبهها لصور التسويق. النظام عندهم بيحدّد كل جزء في العربية ويديله درجة من 1 لـ5 مقارنة بصورة مرجعية. {out("vw", "اقرأ طريقتهم")}.',
                  f'大众汽车集团与 AWS 公布过类似的营销图片检查方法：系统识别每个部件，再与参考照片对比，按 1 到 5 分打分。{out("vw", "查看他们的做法")}。'),
                L('A score for the whole picture hides the problem. A good background can carry a wrong grille.',
                  'لو ادّينا درجة للصورة كلها المشكلة هتستخبى. خلفية حلوة ممكن تعدّي شبكة غلط.',
                  '给整张图打分会掩盖问题，漂亮的背景可能让错误的格栅蒙混过关。'))
    body += two(L('Where we use it', 'بنستخدمه فين', '用在哪里'),
                L('To agree on light, mood and framing before a shoot or a 3D build. When a picture has to show the exact specification a customer will receive, we use photographs or a 3D model made from factory data.',
                  'عشان نتفق على الإضاءة والجو والكادر قبل التصوير أو قبل بناء موديل 3D. ولما الصورة لازم توضّح المواصفات اللي العميل هيستلمها بالظبط، بنستخدم صور حقيقية أو موديل 3D مبني على ملفات المصنع.',
                  '用于在实拍或三维制作之前确定光线、氛围和构图。如果画面必须准确呈现客户将收到的配置，我们使用实拍照片或基于工厂数据的三维模型。'),
                L('The four pictures on this page are AI-generated.', 'الأربع صور اللي في الصفحة دي مولّدة بالذكاء الاصطناعي.', '本页的四张图片均由 AI 生成。'))
    body += end(L('Test a shot', 'جرّب لقطة', '测试一个镜头'), f'type=ailab&amp;ref={s}', ('case-king-long', L('King Long Egypt case', 'مشروع كينج لونج مصر', '金龙埃及案例')), ('guide-shoot-cgi-ai', titles['guide-shoot-cgi-ai'][0]))
    page(s, title, lead, body, 'ai-check-3.jpg', [article(s, title, lead, 'ai-check-3.jpg'), crumbs([first, (s, title)])])

    # ======================================================================
    # Vehicles
    # ======================================================================
    title = L('Films and pictures for vehicles', 'أفلام وصور للعربيات', '车辆影片与图片')
    lead = L('Cars, vans, microbuses, buses and trucks. We film them, build them in 3D and put them on a website that answers the buyer’s questions.',
             'ملاكي وفان وميكروباص وأتوبيس ونقل. بنصوّرهم، وبنبنيهم 3D، وبنعمل لهم موقع يجاوب على أسئلة المشتري.',
             '轿车、厢式车、小巴、客车和卡车。我们负责拍摄、三维制作，并搭建能回答买家问题的网站。')
    methods = lambda: table(L('Photography, 3D and AI compared', 'مقارنة التصوير والـ3D والذكاء الاصطناعي', '实拍、三维与 AI 对比'),
        [L('', '', ''), L('Photography and film', 'تصوير حقيقي', '实拍'), L('3D and CGI', '3D وCGI', '三维与 CGI'), L('AI', 'ذكاء اصطناعي', 'AI')], [
        [L('Best for', 'ينفع لـ', '适合'), L('People, driving, real places, the real cabin', 'ناس وسواقة وأماكن حقيقية والكابينة من جوه', '人物、行驶、真实场景和车内'), L('Colours, versions, cutaways, 360° turns', 'الألوان والنسخ والقطاعات واللفة 360°', '颜色、配置、剖面、360° 展示'), L('Storyboards, mood, a background behind a real photo', 'ستوري بورد وجو الصورة وخلفية ورا صورة حقيقية', '分镜、氛围、为实拍照片更换背景')],
        [L('You need', 'محتاج منك', '您需提供'), L('A clean vehicle, a driver, a place and permits', 'عربية نضيفة وسواق ومكان وتصاريح', '洁净的车辆、司机、场地和许可'), L('Factory CAD, or time to model from photos', 'ملفات CAD من المصنع، أو وقت نبني من الصور', '工厂 CAD 文件，或根据照片建模的时间'), L('Clear photos of every side', 'صور واضحة من كل ناحية', '各个角度的清晰照片')],
        [L('A new colour later', 'لون جديد بعدين', '之后换颜色'), L('Another shoot', 'يوم تصوير تاني', '需要重拍'), L('A new render of the same scene', 'ريندر جديد لنفس المشهد', '同一场景重新渲染'), L('Possible, then every part is checked again', 'ممكن، وبنراجع كل جزء من الأول', '可以，但要重新检查每个部件')],
        [L('Main risk', 'أكبر خطر', '主要风险'), L('Weather, traffic, a scratch nobody saw', 'الجو والزحمة وخدش محدش خد باله منه', '天气、交通、没被发现的划痕'), L('A model built from the wrong version', 'موديل مبني على نسخة غلط', '按错误的配置建模'), L('A detail that doesn’t exist on the real vehicle', 'تفصيلة مش موجودة في العربية الحقيقية', '出现实车上没有的细节')],
    ])
    qa, qd = faq([
        (L('Do you need the vehicle to be in Egypt?', 'لازم العربية تكون في مصر؟', '车辆必须在埃及吗？'),
         L('For a shoot, it has to be where the crew is, in Egypt or China. For 3D we can work from factory files before the first unit lands.', 'للتصوير لازم تكون في نفس مكان الفريق، في مصر أو الصين. لو 3D نقدر نشتغل من ملفات المصنع قبل ما أول عربية توصل.', '实拍需要车辆与团队在同一地点，即埃及或中国。三维制作可以在首批车辆到港前根据工厂文件进行。')),
        (L('We only have photos, no CAD files. Is that a problem?', 'عندي صور بس ومفيش ملفات CAD. ينفع؟', '只有照片，没有 CAD 文件，可以吗？'),
         L('No. A model built from photos takes longer and needs measurements, so tell us early.', 'ينفع. الموديل المبني من الصور بياخد وقت أطول ومحتاج مقاسات، فقولنا من الأول.', '可以。根据照片建模耗时更长，还需要尺寸数据，请尽早告知。')),
        (L('Who checks the technical claims?', 'مين بيراجع المواصفات؟', '谁来核对技术参数？'),
         L('You do, in writing, before the edit is locked. We ask for the approved specification sheet with the brief.', 'أنت، وبموافقة مكتوبة قبل قفل المونتاج. بنطلب ورقة المواصفات المعتمدة مع الطلب.', '由您在剪辑定稿前书面确认。我们会随需求索取经批准的参数表。')),
        (L('Can the same shoot cover the website and social media?', 'نفس يوم التصوير ينفع للموقع والسوشيال؟', '同一次拍摄能同时用于网站和社交媒体吗？'),
         L('Yes, if it is planned that way. Each shot is framed for wide and upright screens, and stills are scheduled between setups.', 'أيوه، لو اتخطط له كده. كل لقطة بتتحسب للعرض وللطول، والصور بيبقى لها وقت بين اللقطات.', '可以，但需要提前规划。每个镜头兼顾横屏与竖屏，并在布景间隙安排拍摄照片。')),
    ])
    proof = [('case-king-long', f'<img src="/king-site.jpg" alt="" loading="lazy" decoding="async">', L('King Long Egypt', 'كينج لونج مصر', '金龙汽车埃及'), L('A trilingual website, model comparison and social channels.', 'موقع بتلات لغات ومقارنة موديلات وإدارة السوشيال.', '三语网站、车型对比与社交账号运营。')),
             ('breakdown-haval', loop('haval', 'blue.jpg'), 'HAVAL Jolion Pro', L('Camera and edit, for another production company.', 'تصوير ومونتاج لحساب شركة إنتاج تانية.', '受其他制作公司委托，负责摄影与剪辑。'))]
    body = head([('services', L('Services', 'الخدمات', '服务'))], title, lead)
    body += '<div class="mk-cards">' + ''.join(f'<a href="{R(k)}"><figure>{m}</figure><h2>{t}</h2><p>{c}</p></a>' for k, m, t, c in proof) + '</div>'
    body += sec(L('A microbus isn’t sold like a car', 'الميكروباص مش بيتباع زي الملاكي', '小巴的卖法与轿车不同'), rows([
        (L('Vans and microbuses', 'فان وميكروباص', '厢式车与小巴'), L('The buyer lives off it. Show the sliding door with someone getting in, the last row with an adult in it, and the space left for bags. Say whether the seat count includes the driver.', 'المشتري عايش منها. ورّيه الباب الجرّار وحد بيركب، وآخر صف وفيه راجل قاعد، ومكان الشنط. وقول العدد بالسواق ولا من غيره.', '买家靠它谋生。拍出有人上车时的滑门、坐着成年人的最后一排，以及行李空间。说明座位数是否包含司机。')),
        (L('Buses', 'أتوبيسات', '客车'), L('A fleet manager looks for boarding time, luggage and service access. One continuous walk from the door to the back seat answers more than ten cuts.', 'مدير الأسطول بيدوّر على سرعة الركوب والشنط وسهولة الصيانة. مشوار واحد من الباب لآخر كرسي بيجاوب أكتر من عشر لقطات.', '车队经理关注上车速度、行李舱和检修便利。从车门走到后排的一镜到底，胜过十个剪辑镜头。')),
        (L('Trucks', 'نقل', '卡车'), L('Film it loaded. The bed, the turning circle and the view from the cab matter more than a beauty shot of the grille.', 'صوّره محمّل. الصندوق ونصف قطر الدوران والرؤية من الكابينة أهم من لقطة حلوة للشبكة.', '要拍满载状态。货厢、转弯半径和驾驶室视野，比格栅的特写更重要。')),
        (L('Cars', 'ملاكي', '轿车'), L('Shape and light come first, then the cabin. Most people will see it upright on a phone, for a few seconds.', 'الشكل والنور الأول، وبعدهم الكابينة. أغلب الناس هتشوفها بالطول على الموبايل لكام ثانية.', '先是造型与光线，再是内饰。多数人会在手机上竖屏看几秒钟。')),
    ]))
    body += f'<section class="mk-sec"><h2 style="margin-bottom:clamp(22px,2.6vw,56px)">{L("Photograph, 3D or AI", "تصوير ولا 3D ولا ذكاء اصطناعي", "实拍、三维还是 AI")}</h2>{methods()}</section>'
    body += two(L('Send us this', 'ابعت لنا إيه', '请提供'),
                L('The exact version and model year, the approved specification sheet, and photos of all four sides. Add CAD or 3D files if the factory shares them.',
                  'النسخة وسنة الموديل بالظبط، وورقة المواصفات المعتمدة، وصور من الأربع نواحي. ولو المصنع بيدّي ملفات CAD أو 3D ابعتها.',
                  '准确的配置和年款、经批准的参数表，以及车辆四面的照片。如工厂提供 CAD 或三维文件，也请一并发送。'),
                L('Then the date the vehicle arrives and the date you need the film. The gap between those two dates helps decide the method.',
                  'وبعدها معاد وصول العربية ومعاد الإعلان. الفرق بين المعادين بيساعدنا نختار الطريقة.',
                  '再告诉我们车辆到达日期和影片交付日期。两个日期之间的间隔有助于决定制作方式。'))
    body += sec(L('Questions', 'أسئلة', '常见问题'), qa)
    body += end(L('Send the vehicle details', 'ابعت تفاصيل العربية', '提交车辆资料'), 'type=auto&amp;ref=automotive', ('pricing', L('How we price', 'بنسعّر إزاي', '报价方式')), ('guide-car-ad-cost', titles['guide-car-ad-cost'][0]))
    service = {'@context': 'https://schema.org', '@type': 'Service', 'name': title, 'description': lead, 'serviceType': 'Automotive film, CGI and web production',
               'provider': {'@type': 'Organization', 'name': 'RASMY Group', 'url': home + '/'}, 'areaServed': ['Egypt', 'China'], 'url': home + R('automotive')}
    page('automotive', title, lead, body, 'blue.jpg', [service, qd, crumbs([('services', L('Services', 'الخدمات', '服务')), ('automotive', title)])])

    # ======================================================================
    # Pricing
    # ======================================================================
    title = L('How we price a project', 'بنسعّر المشروع إزاي', '项目如何报价')
    lead = L('You get one written quote for the whole job. It lists our work and the supplier costs separately, so you can see what each decision adds.',
             'بتاخد عرض سعر واحد مكتوب للشغل كله. فيه شغلنا لوحده وتكلفة الموردين لوحدها، عشان تشوف كل قرار بيزوّد إيه.',
             '整个项目一份书面报价，分别列出我们的费用和供应商成本，每个决定的影响一目了然。')
    qa, qd = faq([
        (L('Why isn’t there a price list here?', 'ليه مفيش قايمة أسعار هنا؟', '为什么没有价目表？'),
         L('Two thirty-second films can be a one-room shoot or a road closure with four vehicles. A single number would be wrong for one of you. Send the brief and we price that job.', 'فيلمين 30 ثانية ممكن واحد يبقى في أوضة واحدة والتاني فيه قفل شارع وأربع عربيات. رقم واحد هيبقى غلط لواحد فيكم. ابعت التفاصيل ونسعّر شغلك أنت.', '同样是 30 秒，一支可能在一个房间拍完，另一支可能要封路并动用四辆车。一个数字必然对其中一方不准确。提交需求后，我们按您的项目报价。')),
        (L('Can I give you a budget first?', 'ينفع أقولك الميزانية الأول؟', '可以先告诉你们预算吗？'),
         L('Please do. We’ll tell you what fits it and what to leave out.', 'ياريت. هنقولك إيه اللي يمشي معاها وإيه اللي نشيله.', '非常欢迎。我们会说明预算内能做什么、可以舍去什么。')),
        (L('What happens if the scope changes?', 'لو المطلوب اتغيّر؟', '需求变更怎么办？'),
         L('We stop and send the difference in writing. Nothing extra is billed before you approve it.', 'بنقف ونبعت الفرق مكتوب. مفيش حاجة زيادة بتتحسب قبل موافقتك.', '我们会暂停，并书面说明差额。未经您同意，不会产生额外费用。')),
        (L('Is ad spend included?', 'فلوس الإعلانات الممولة داخلة؟', '广告投放费用包含在内吗？'),
         L('No. Media budget goes to the platform and is quoted apart from production.', 'لأ. ميزانية الإعلانات بتتدفع للمنصة، ومنفصلة عن الإنتاج.', '不包含。投放预算支付给平台，与制作费用分开。')),
    ])
    body = head([('services', L('Services', 'الخدمات', '服务'))], title, lead)
    body += '<div class="mk-figures">' + ''.join(f'<div><h2 style="margin-bottom:14px">{t}</h2><p>{c}</p></div>' for t, c in [
        (L('By project', 'بالمشروع', '按项目'), L('A film, a website or a launch with a clear end. Fixed scope and a fixed price, agreed before we start. This suits most first jobs.', 'فيلم أو موقع أو إطلاق له نهاية واضحة. المطلوب ثابت والسعر ثابت، ومتفق عليهم قبل ما نبدأ. ده الأنسب لأغلب أول شغل بينا.', '影片、网站或有明确终点的发布项目。开工前确定范围与总价。首次合作通常适合这种方式。')),
        (L('By month', 'بالشهر', '按月'), L('Social channels, a content calendar or a website that keeps changing. We agree a monthly amount of work and review it with you.', 'سوشيال أو خطة محتوى أو موقع بيتغيّر باستمرار. بنتفق على كمية شغل كل شهر ونراجعها معاك.', '社交账号、内容日历或持续更新的网站。约定每月工作量并共同复盘。')),
        (L('By day', 'باليوم', '按天'), L('Camera, edit or production support for a team that already has its own plan.', 'تصوير أو مونتاج أو تنسيق إنتاج لفريق عنده خطته جاهزة.', '为已有方案的团队提供摄影、剪辑或制片支持。')),
    ]) + '</div>'
    body += sec(L('Six things that move the number', '6 حاجات بتحرّك الرقم', '影响价格的六个因素'), rows([
        (L('Shoot days', 'أيام التصوير', '拍摄天数'), L('Every extra day brings back the whole crew and all the equipment. Filming two scenes in one place is the easiest saving.', 'كل يوم زيادة بيرجّع الفريق والمعدات كلهم. تصوير مشهدين في نفس المكان أسهل توفير.', '每多一天，整个团队和设备都要再来一次。在同一地点拍两场戏，是最容易的节省方式。')),
        (L('Places', 'الأماكن', '场地'), L('Rent, permits, travel, and light we don’t control.', 'إيجار وتصاريح وتنقلات، ونور مش في إيدينا.', '租金、许可、交通，以及无法控制的光线。')),
        (L('What exists already', 'اللي عندك جاهز', '已有素材'), L('Factory 3D files, approved text, a logo in vector and past footage all cut work we would otherwise charge for.', 'ملفات 3D من المصنع ونصوص معتمدة ولوجو فيكتور ومادة قديمة. كل ده شغل مش هنحسبه عليك.', '工厂三维文件、已批准的文案、矢量标志和过往素材，都能省去原本要收费的工作。')),
        (L('Versions', 'النسخ', '版本'), L('Wide and upright, 30 and 15 seconds, Arabic and English. Three choices like that already make eight files.', 'عرض وطول، و30 و15 ثانية، وعربي وإنجليزي. تلات اختيارات زي دول عملوا 8 ملفات.', '横屏与竖屏、30 秒与 15 秒、阿语与英语。三项选择就是八个文件。')),
        (L('Where it runs', 'هيتعرض فين', '投放渠道'), L('Music, actors and voice are licensed by country, channel and length of time. A page post costs less to clear than TV.', 'الموسيقى والممثلين والتعليق الصوتي ليهم حقوق بالدولة والقناة والمدة. بوست على الصفحة حقوقه أقل من التلفزيون.', '音乐、演员和配音按国家、渠道和期限授权。主页帖文的授权费用低于电视。')),
        (L('The deadline', 'المعاد', '交付期限'), L('A short deadline means people working in parallel, and that costs more.', 'المعاد القصير معناه ناس أكتر شغالة في نفس الوقت، وده بيكلف أكتر.', '期限紧就需要多人并行，成本随之上升。')),
    ]))
    body += two(L('In every quote', 'في كل عرض سعر', '每份报价都会写明'),
                L('What you receive, file by file. How many review rounds are included. The delivery dates. Usage rights and how long they last. The payment stages.',
                  'هتستلم إيه، ملف ملف. كام مرة تعديل داخلين في السعر. مواعيد التسليم. حقوق الاستخدام ومدتها. ومراحل الدفع.',
                  '逐项列出交付文件、包含的修改轮次、交付日期、使用权及期限、付款阶段。'),
                L(f'If you’re comparing us with someone else, use the checklist in {to("guide-car-ad-cost", "this guide")} on both quotes.',
                  f'لو بتقارننا بحد تاني، استخدم القايمة اللي في {to("guide-car-ad-cost", "الدليل ده")} على العرضين.',
                  f'如果您在比较多家报价，可用{to("guide-car-ad-cost", "这份指南")}中的清单逐一核对。'))
    body += sec(L('Questions', 'أسئلة', '常见问题'), qa)
    body += end(L('Ask for a quote', 'اطلب عرض سعر', '申请报价'), 'ref=pricing', ('plan', L('Combine services', 'اختار أكتر من خدمة', '组合服务')), ('agencies', L('Working with agencies', 'شغلنا مع الوكالات', '与代理商合作')))
    page('pricing', title, lead, body, 'about.webp', [qd, crumbs([('services', L('Services', 'الخدمات', '服务')), ('pricing', title)])])

    # ======================================================================
    # Agencies
    # ======================================================================
    title = L('For agencies and production houses', 'للوكالات وشركات الإنتاج', '面向代理商与制作公司')
    lead = L('Your client, your name on the work. We take the part you don’t have a team for this month.',
             'العميل عميلك والشغل باسمك. إحنا بناخد الجزء اللي مش عندك له فريق الشهر ده.',
             '客户是您的，作品署您的名。您本月缺人手的部分交给我们。')
    qa, qd = faq([
        (L('Will you contact our client?', 'هتكلموا العميل بتاعنا؟', '你们会联系我们的客户吗？'),
         L('No. Everything goes through you unless you ask us to join a call.', 'لأ. كل حاجة عن طريقك، إلا لو طلبت مننا ندخل مكالمة.', '不会。除非您邀请我们参加会议，否则一切通过您沟通。')),
        (L('Can you show the work in your portfolio?', 'هتحطوا الشغل في البورتفوليو؟', '你们会把作品放进作品集吗？'),
         L('Only with your written permission, and with your role named.', 'بموافقة مكتوبة منك بس، ومع ذكر دور شركتك.', '仅在获得您的书面许可后展示，并注明贵公司的角色。')),
        (L('Do you sign our NDA?', 'بتوقّعوا اتفاقية سرية؟', '可以签保密协议吗？'),
         L('Yes, send it with the brief before you share files.', 'أيوه. ابعتها مع الطلب قبل ما تبعت أي ملفات.', '可以。请在分享文件之前随需求一并发送。')),
        (L('Who owns the project files?', 'ملفات المشروع بتاعة مين؟', '工程文件归谁所有？'),
         L('It’s written in the quote. Tell us at the start if you need working files, because it changes how we build and license things.', 'ده بيتكتب في العرض. قولنا من الأول لو محتاج ملفات الشغل المفتوحة، لأن ده بيفرق في طريقة التنفيذ والتراخيص.', '会在报价中写明。如需工程源文件请一开始就说明，这会影响制作和授权方式。')),
    ])
    body = head([('services', L('Services', 'الخدمات', '服务'))], title, lead)
    body += rows([
        (L('A shoot in Egypt or China', 'تصوير في مصر أو الصين', '在埃及或中国拍摄'), L('Crew, locations, equipment and translation. Your director can be on set or on a call.', 'فريق وأماكن ومعدات وترجمة. المخرج بتاعك في الموقع أو معانا على مكالمة.', '团队、场地、设备和翻译。您的导演可以到场，也可以远程参与。')),
        (L('The edit and all its versions', 'المونتاج وكل نسخه', '剪辑及所有版本'), L('One master, then the cut-downs, sizes and languages your media plan needs.', 'نسخة أساسية، وبعدها النسخ القصيرة والمقاسات واللغات اللي خطتك محتاجاها.', '一个母版，再按投放计划制作短版、各尺寸和各语言版本。')),
        (L('A shot that’s hard to film', 'لقطة صعبة التصوير', '难以实拍的镜头'), L('Previsualisation, 3D and AI tests. You see a still frame before anything moves.', 'تصوّر مبدئي وتجارب 3D وذكاء اصطناعي. بتشوف كادر ثابت قبل أي حركة.', '预演、三维和 AI 测试。先看静帧，再做动态。')),
        (L('The campaign website', 'موقع الحملة', '活动网站'), L('Design and code, in Arabic, English and Chinese if you need them.', 'تصميم وبرمجة، بالعربي والإنجليزي والصيني لو محتاج.', '设计与开发，可提供阿语、英语和中文版本。')),
    ])
    body += two(L('We’ve been on your side of it', 'اشتغلنا من نفس المكان', '我们也做过这样的角色'),
                L(f'Pola filmed and edited the {to("case-haval", "HAVAL")} and {to("case-morshedy", "Morshedy")} films on assignment for other companies. Each case page says so.',
                  f'بولا صوّر وعمل مونتاج فيلم {to("case-haval", "HAVAL")} وفيلم {to("case-morshedy", "المرشدي")} بتكليف من شركات تانية، ومكتوب كده في صفحة كل مشروع.',
                  f'Pola 受其他公司委托拍摄并剪辑了{to("case-haval", "哈弗")}和 {to("case-morshedy", "Morshedy")} 影片。每个案例页都已注明。'),
                L('The same rule protects you. If your agency made the campaign, we won’t present it as ours.',
                  'نفس القاعدة بتحميك. لو الحملة بتاعة وكالتك، مش هنعرضها على إنها بتاعتنا.',
                  '同样的原则也保护您：如果活动由贵公司主导，我们不会当作自己的作品展示。'))
    body += sec(L('To start', 'عشان نبدأ', '开始合作'), rows([
        (L('Send', 'ابعت', '发送'), L('The brief, the board or script, the delivery list and the date you promised your client.', 'الطلب والستوري بورد أو السكريبت وقايمة التسليم والمعاد اللي اديته لعميلك.', '需求、分镜或脚本、交付清单，以及您向客户承诺的日期。')),
        (L('We reply', 'نرد عليك', '我们回复'), L('What we’d take on, what worries us, and one quote in your name or ours.', 'هناخد إيه، وإيه اللي قالقنا، وعرض سعر واحد باسمك أو باسمنا.', '我们能承担的部分、我们的顾虑，以及一份以您或我们名义出具的报价。')),
    ]))
    body += sec(L('Questions', 'أسئلة', '常见问题'), qa)
    body += end(L('Send a brief', 'ابعت الطلب', '提交需求'), 'ref=agencies', ('breakdowns', bd), ('pricing', L('How we price', 'بنسعّر إزاي', '报价方式')))
    page('agencies', title, lead, body, 'guest.jpg', [qd, crumbs([('services', L('Services', 'الخدمات', '服务')), ('agencies', title)])])

    # ======================================================================
    # Guides
    # ======================================================================
    gt = L('Before you ask for a quote', 'قبل ما تطلب عرض سعر', '询价之前')
    lead = L('Three questions we’d want answered if we were the client.', 'تلات أسئلة لو كنا مكان العميل كنا هنسألهم.', '如果我们是客户，会先弄清这三个问题。')
    lst = ''.join(f'<a href="{R(g)}"><h2>{titles[g][0]}</h2><p>{titles[g][1]}</p><i aria-hidden="true"></i></a>' for g in GUIDES)
    groot = ('guides', L('Guides', 'أدلة', '指南'))
    page('guides', gt, lead, head([('index', L('Home', 'الرئيسية', '首页'))], gt, lead) + f'<div class="mk-list">{lst}</div>'
         + end(L('Start a project', 'ابدأ مشروعك', '发起项目'), 'ref=guides', ('breakdowns', bd)), 'red.jpg', [crumbs([('index', L('Home', 'الرئيسية', '首页')), groot])])

    # Guide 1: cost
    g = GUIDES[0]
    title, lead = titles[g]
    body = head([groot], title, L(
        f'In Egypt, one published estimate runs from EGP 15,000 for a simple social ad to 150,000 and up for TV-level work. Here is what moves the figure, checked {checked}.',
        f'فيه تقدير منشور في مصر بيبدأ من 15,000 جنيه لإعلان سوشيال بسيط، وبيوصل لـ150,000 وأكتر لمستوى التلفزيون. وده اللي بيحرّك الرقم. راجعنا الأسعار يوم {checked}.',
        f'在埃及，一份公开估算显示：简单的社交广告 1.5 万埃镑起，电视级制作 15 万埃镑以上。以下是影响价格的因素，核对日期 {checked}。'))
    body += '<div class="mk-figures">' + ''.join(f'<div><b><span class="mk-num">{n}</span></b><p>{t}</p></div>' for n, t in [
        (L('EGP 150,000 and up', 'من 150,000 جنيه', '15 万埃镑起'), L(f'TV-level production in Egypt, several shoot days, from {out("egypt", "Aelaany’s market estimate")}, 2026. The same page puts a premium brand ad at 50,000–120,000 and a standard social ad at 15,000–35,000.', f'إنتاج بمستوى التلفزيون في مصر وأكتر من يوم تصوير، من {out("egypt", "تقدير وكالة إعلاني للسوق")}، 2026. نفس الصفحة حاطة الإعلان المميز بين 50,000 و120,000، وإعلان السوشيال العادي بين 15,000 و35,000.', f'埃及电视级制作，多个拍摄日，来自 {out("egypt", "Aelaany 的市场估算")}，2026 年。同一页面中，高端品牌广告为 5 万至 12 万，普通社交广告为 1.5 万至 3.5 万。')),
        (L('SAR 40,000–150,000', '40,000–150,000 ريال', '4 万–15 万里亚尔'), L(f'A 30-second TV commercial in Saudi Arabia, from {out("saudi", "Fast Digital’s price guide")}, updated January 2026.', f'إعلان تلفزيون 30 ثانية في السعودية، من {out("saudi", "دليل أسعار Fast Digital")}، محدّث في يناير 2026.', f'沙特一支 30 秒电视广告，来自 {out("saudi", "Fast Digital 价格指南")}，2026 年 1 月更新。')),
        (L('From $25,000', 'من 25,000 دولار', '2.5 万美元起'), L(f'A CGI brand film of 30 to 60 seconds, from {out("cgi", "High End VFX")}. Before tax.', f'فيلم CGI من 30 لـ60 ثانية، من {out("cgi", "High End VFX")}. قبل الضريبة.', f'30 至 60 秒 CGI 品牌短片，来自 {out("cgi", "High End VFX")}，不含税。')),
    ]) + '</div>'
    body += f'<p class="mk-note" style="margin-top:24px">{L("These are other companies’ figures. They aren’t RASMY prices.", "دي أرقام شركات تانية، مش أسعار رسمي.", "以上为其他公司的数据，并非 RASMY 的报价。")}</p>'
    body += two(L('Same van, two budgets', 'نفس العربية، ميزانيتين', '同一辆车，两种预算'),
                L('Take one microbus and one thirty-second film. In the first version it stands in a hall, one person opens the door, and the crew goes home that evening.',
                  'خد ميكروباص واحد وفيلم 30 ثانية. في النسخة الأولى العربية واقفة في قاعة، وواحد بيفتح الباب، والفريق بيروّح في نفس اليوم.',
                  '同一辆小巴，同样 30 秒。第一种方案：车停在大厅里，一个人打开车门，团队当晚收工。'),
                L('In the second it drives through downtown at dawn with passengers. Now you’re paying for a permit, a second vehicle to film from, actors, a night of preparation and a spare day in case it rains.',
                  'في التانية ماشية في وسط البلد الفجر وفيها ركاب. دلوقتي بتدفع تصريح، وعربية تانية نصوّر منها، وممثلين، وليلة تجهيز، ويوم احتياطي لو مطرت.',
                  '第二种方案：黎明时分载着乘客穿过市中心。这时要支付许可费、跟拍车、演员、前一晚的准备，以及防雨的备用日。'),
                L('Both are fair prices for a thirty-second film. Decide which one you’re asking for before you collect quotes, or you’ll compare two different jobs.',
                  'السعرين مظبوطين لفيلم 30 ثانية. حدّد أنت طالب أنهي فيهم قبل ما تلم عروض، عشان ما تقارنش شغلانتين مختلفين.',
                  '两种价格对 30 秒影片都合理。询价前先确定要哪一种，否则比较的是两个不同的项目。'))
    qrows = [
        [L('Preparation', 'التحضير', '前期'), L('Idea, script, shot list, location visit', 'الفكرة والسكريبت وقايمة اللقطات ومعاينة المكان', '创意、脚本、镜头表、勘景'), L('A location you only see on the day', 'مكان ما حدش عاينه قبل التصوير', '拍摄当天才第一次见到场地')],
        [L('Shoot', 'التصوير', '拍摄'), L('Number of days, hours in a day, crew by role, camera and lights', 'عدد الأيام وساعات اليوم والفريق بالأدوار والكاميرا والإضاءة', '天数、每日时长、各岗位人员、摄影与灯光设备'), L('Overtime with no rate written', 'وقت إضافي من غير سعر مكتوب', '加班费未写明标准')],
        [L('Vehicle', 'العربية', '车辆'), L('Transport, cleaning, fuel, insurance, driver', 'النقل والتنضيف والبنزين والتأمين والسواق', '运输、清洁、燃油、保险、司机'), L('Nobody named to wash it between shots', 'محدش مسؤول عن تنضيفها بين اللقطات', '没人负责镜头间的清洁')],
        [L('Edit and sound', 'المونتاج والصوت', '剪辑与声音'), L('Edit, colour, sound mix, voice, music licence', 'مونتاج وألوان ومكساج وتعليق صوتي ورخصة موسيقى', '剪辑、调色、混音、配音、音乐授权'), L('“Music included” with no licence attached', '«شامل الموسيقى» من غير رخصة', '写着“含音乐”却没有授权文件')],
        [L('Versions', 'النسخ', '版本'), L('Each length, size and language, listed', 'كل مدة ومقاس ولغة مكتوبين', '逐一列出时长、尺寸和语言'), L('An upright version cropped as an afterthought', 'نسخة بالطول مقصوصة في الآخر', '事后草草裁切的竖屏版')],
        [L('Changes', 'التعديلات', '修改'), L('How many rounds, and what counts as one', 'كام مرة، وإيه اللي يتحسب مرة', '轮次数量及每轮的定义'), L('“Unlimited revisions”', '«تعديلات بلا حدود»', '“无限次修改”')],
        [L('Rights', 'الحقوق', '权利'), L('Countries, channels and how long', 'الدول والقنوات والمدة', '国家、渠道和期限'), L('Rights that end before your campaign does', 'حقوق بتخلص قبل الحملة ما تخلص', '授权在活动结束前就到期')],
    ]
    body += (f'<section class="mk-sec"><h2 style="margin-bottom:clamp(22px,2.6vw,56px)">{L("Read the quote line by line", "اقرأ العرض سطر سطر", "逐行看懂报价")}</h2>'
             + table(L('What a quote should list', 'المفروض عرض السعر يكون فيه إيه', '报价应包含的内容'), ['', L('Should be written', 'لازم يكون مكتوب', '应写明'), L('Ask if you see this', 'اسأل لو شفت ده', '看到这些要追问')], qrows) + '</section>')
    body += sec(L('Spend less without it showing', 'توفّر من غير ما يبان', '省钱而不露痕迹'), rows([
        (L('One place, two looks', 'مكان واحد وشكلين', '一个场地，两种效果'), L('Turn the camera round and change the light. Moving the crew across Cairo can cost half a day.', 'لِف الكاميرا وغيّر الإضاءة. نقل الفريق من ناحية لناحية في القاهرة ممكن ياكل نص يوم.', '转个机位，换个灯光。让团队横穿开罗可能要花掉半天。')),
        (L('Plan the upright version first', 'خطّط النسخة الطولية الأول', '先规划竖屏版'), L('If most of your audience is on a phone, frame for it on set. Fixing it later means losing the edges of the vehicle.', 'لو أغلب جمهورك على الموبايل، ظبط الكادر له في التصوير. لو سبتها للآخر هتخسر أطراف العربية.', '如果观众大多用手机，就在现场按竖屏构图。后期再改，会裁掉车身边缘。')),
        (L('Take stills on the same day', 'خد صور في نفس اليوم', '同一天拍照片'), L('The vehicle is clean and the lights are up. Leave time for photographs at each setup.', 'العربية نضيفة والإضاءة واقفة. اطلب وقت للصور في كل كادر.', '车已洁净，灯已架好。每个布景留些时间拍照。')),
    ]))
    body += end(L('Get a quote for your film', 'اطلب عرض سعر لفيلمك', '为您的影片询价'), f'type=auto&amp;ref={g}', ('pricing', L('How we price', 'بنسعّر إزاي', '报价方式')), (GUIDES[1], titles[GUIDES[1]][0]))
    page(g, title, lead, body, 'red.jpg', [article(g, title, lead, 'red.jpg'), crumbs([groot, (g, title)])])

    # Guide 2: method
    g = GUIDES[1]
    title, lead = titles[g]
    body = head([groot], title, L(
        'Film it if people or driving matter. Build it in 3D if you’ll need many colours and versions. Use AI to explore, and check every part before a customer sees it.',
        'صوّرها لو الناس أو السواقة هم الأساس. ابنيها 3D لو هتحتاج ألوان ونسخ كتير. واستخدم الذكاء الاصطناعي في التجارب، وراجع كل جزء قبل ما العميل يشوفه.',
        '人物或行驶是重点时，选择实拍；需要多种颜色和配置时，用三维；AI 用于探索，并在客户看到之前检查每个部件。'))
    body += methods()
    body += two(L('One film, 2,076 attempts', 'فيلم واحد و2,076 محاولة', '一部影片，2,076 次生成'),
                L(f'For the Haval H6 in Brazil, GWM and its agency Jellyfish generated 2,076 scenes with Google’s AI and used 37 of them in a 90-second film. That’s about 56 generated for each one kept. It took 56 days, roughly half their usual time. {out("gwm", "Google Cloud’s case study")}.',
                  f'في إطلاق Haval H6 في البرازيل، GWM ووكالة Jellyfish ولّدوا 2,076 مشهد بالذكاء الاصطناعي من Google واستخدموا 37 منهم في فيلم 90 ثانية. يعني حوالي 56 محاولة لكل مشهد اتستخدم. الشغل خد 56 يوم، تقريبًا نص المدة المعتادة عندهم. {out("gwm", "دراسة الحالة من Google Cloud")}.',
                  f'在巴西推出哈弗 H6 时，长城汽车与代理商 Jellyfish 用谷歌 AI 生成了 2,076 个场景，90 秒影片中采用了 37 个，约每 56 次生成保留一个。整个过程 56 天，约为以往的一半。{out("gwm", "谷歌云案例")}。'),
                L('So AI saved time, and somebody still had to look at two thousand scenes and reject most of them. Budget for that person.',
                  'يعني الذكاء الاصطناعي وفّر وقت، بس فيه حد قعد شاف ألفين مشهد ورفض أغلبهم. احسب حساب الشخص ده في الميزانية.',
                  'AI 节省了时间，但仍要有人看完两千多个场景并淘汰大部分。预算里要有这个人。'))
    body += sec(L('Choose by the shot', 'اختار حسب اللقطة', '按镜头选择'), rows([
        (L('A family getting in', 'عيلة بتركب', '一家人上车'), L('Film it. Hands on a handle and a child climbing a step are hard to fake and cheap to shoot.', 'تصوير. إيد على مقبض وطفل بيطلع سلمة حاجات صعب تتقلّد وسهل تتصور.', '实拍。握住把手的手、爬上踏板的孩子，难以伪造，却很容易拍。')),
        (L('Six colours on one background', '6 ألوان على خلفية واحدة', '同一背景下的六种颜色'), L('3D. Once the scene is lit, each colour is a render.', '3D. أول ما المشهد يتظبط، كل لون ريندر جديد.', '三维。场景布光完成后，每种颜色只需一次渲染。')),
        (L('The engine, opened up', 'الموتور من جوه', '发动机剖面'), L('3D, from factory data only.', '3D، ومن ملفات المصنع بس.', '三维，且只用工厂数据。')),
        (L('A launch idea for Thursday’s meeting', 'فكرة إطلاق لاجتماع الخميس', '周四会议要用的发布创意'), L('AI. Label it as a concept and don’t publish it as the product.', 'ذكاء اصطناعي. اكتب عليه إنه تصوّر وما تنشروش على إنه المنتج.', 'AI。标明是概念图，不要当作产品发布。')),
        (L('The real van in a place you can’t film', 'العربية الحقيقية في مكان صعب تصوّر فيه', '实车出现在难以拍摄的地点'), L('Photograph the vehicle in matching light, then build the background. The vehicle stays real.', 'صوّر العربية في إضاءة مناسبة، وبعدها اعمل الخلفية. العربية نفسها تفضل حقيقية.', '在匹配的光线下拍摄车辆，再制作背景。车始终是真的。')),
    ]))
    body += two(L('Tell people', 'قول للناس', '告诉观众'),
                L(f'If a picture was generated, write it next to the picture. {to("breakdown-ai-vehicle", "Our own AI vehicle test")} shows what we check before that label goes on.',
                  f'لو الصورة مولّدة، اكتب ده جنبها. {to("breakdown-ai-vehicle", "تجربتنا على عربية بالذكاء الاصطناعي")} فيها اللي بنراجعه قبل ما نكتب الجملة دي.',
                  f'生成的图片，应在旁边注明。{to("breakdown-ai-vehicle", "我们的 AI 车辆测试")}展示了标注之前的检查内容。'))
    body += end(L('Ask which one fits', 'اسألنا أنهي أنسب', '咨询适合的方式'), f'type=auto&amp;ref={g}', ('automotive', L('Films for vehicles', 'أفلام العربيات', '车辆影片')), (GUIDES[2], titles[GUIDES[2]][0]))
    page(g, title, lead, body, 'ai-check-3.jpg', [article(g, title, lead, 'ai-check-3.jpg'), crumbs([groot, (g, title)])])

    # Guide 3: 30 seconds
    g = GUIDES[2]
    title, lead = titles[g]
    body = head([groot], title, L(
        'Thirty seconds at 25 frames a second is 750 pictures. Each one has to be planned, lit, chosen and checked.',
        '30 ثانية على 25 كادر في الثانية يعني 750 صورة. كل واحدة فيهم محتاجة تخطيط وإضاءة واختيار ومراجعة.',
        '30 秒、每秒 25 帧，就是 750 幅画面。每一幅都需要规划、布光、挑选和检查。'))
    body += '<div class="mk-figures">' + ''.join(f'<div><b><span class="mk-num">{n}</span></b><p>{t}</p></div>' for n, t in [
        (N(b, 750), L('frames in the film', 'كادر في الفيلم', '帧组成整部影片')),
        ('≈ ' + N(b, 24), L(f'shots, if you cut at the pace of our {to("breakdown-haval", "HAVAL excerpt")}: 32 frames each', f'لقطة، لو قطعت بنفس إيقاع {to("breakdown-haval", "فيلم HAVAL")}: كل لقطة 32 كادر', f'个镜头，若按我们{to("breakdown-haval", "哈弗节选")}的节奏剪辑，每个约 32 帧')),
        (L('125 h', '125 ساعة', '125 小时'), L('to render once on one machine, if a 3D frame takes ten minutes', 'ريندر على جهاز واحد، لو كادر الـ3D بياخد 10 دقايق', '单机渲染一遍，假设每帧三维画面需十分钟')),
    ]) + '</div>'
    body += sec(L('In order', 'بالترتيب', '制作顺序'), rows([
        (L('One sentence', 'جملة واحدة', '一句话'), L('What should someone remember the next day? If the brief has four answers, choose one and make three more films later.', 'عايز الناس تفتكر إيه تاني يوم؟ لو عندك أربع إجابات، اختار واحدة واعمل بالباقي أفلام بعدين.', '希望观众第二天记得什么？如果有四个答案，先选一个，其余留给以后的影片。')),
        (L('The board', 'الستوري بورد', '分镜'), L('Every shot drawn, with its length. Add the lengths up. If it comes to 41 seconds, cut now, while cutting is free.', 'كل لقطة مرسومة وجنبها مدتها. اجمع المدد. لو طلعت 41 ثانية، شيل دلوقتي والشيل لسه ببلاش.', '画出每个镜头并标注时长，然后相加。如果总计 41 秒，现在就删，此时删减不花钱。')),
        (L('A rough version', 'نسخة مبدئية', '粗样'), L('Boards or simple 3D cut to music. This is the last cheap place to change your mind, so show it to the person who signs.', 'الرسومات أو 3D بسيط متقطّع على الموسيقى. ده آخر مكان تغيّر فيه رأيك بتكلفة قليلة، فورّيه لصاحب القرار.', '用分镜或简单三维配上音乐剪辑。这是最后一个低成本修改的机会，请给拍板的人看。')),
        (L('The shoot', 'التصوير', '拍摄'), L('Start with the shots that need the vehicle spotless and the shots that need the sun. Dust and evening both arrive on their own.', 'ابدأ باللقطات اللي محتاجة العربية نضيفة واللي محتاجة الشمس. التراب والمغرب بييجوا لوحدهم.', '先拍需要车身洁净和需要阳光的镜头。灰尘和傍晚都会不请自来。')),
        (L('Picture lock', 'قفل الصورة', '画面定剪'), L('The order and the length stop changing. Colour, sound and effects begin only after that, because each one is tied to exact frames.', 'الترتيب والمدة بيثبتوا. الألوان والصوت والمؤثرات بيبدأوا بعدها، لأن كل واحد فيهم مربوط بكادرات محددة.', '顺序和时长不再改动。调色、声音和特效在此之后才开始，因为它们都对应具体的帧。')),
        (L('Sound', 'الصوت', '声音'), L('Door, switch, engine, room. Record the real vehicle on the shoot day. Watch the film on mute as well, since many people will.', 'الباب والمفتاح والموتور والمكان. سجّل صوت العربية الحقيقي يوم التصوير. واتفرّج على الفيلم من غير صوت كمان، لأن ناس كتير هتشوفه كده.', '车门、开关、引擎、环境声。拍摄当天录下实车声音。也要静音看一遍，因为很多人会这样看。')),
        (L('The files', 'الملفات', '交付文件'), L('Wide, upright and square, with and without text, plus a still for the cover. Open every one on a phone before it goes out.', 'بالعرض وبالطول ومربع، بكتابة ومن غير، وصورة للغلاف. افتح كل ملف على موبايل قبل ما يتبعت.', '横屏、竖屏和方形，带字与不带字，外加封面图。发出前在手机上逐个打开检查。')),
    ]))
    body += two(L('Where the time goes in 3D', 'الوقت بيروح فين في الـ3D', '三维制作的时间花在哪里'),
                L('Ten minutes a frame is an example, and yours may be two or forty. At ten, 750 frames take 125 hours on one computer, or 12.5 hours on ten. A second pass after your notes doubles it.',
                  'العشر دقايق للكادر مثال، وممكن تبقى دقيقتين أو أربعين. على عشرة، الـ750 كادر محتاجين 125 ساعة على جهاز واحد، أو 12.5 ساعة على عشر أجهزة. وأي ريندر تاني بعد ملاحظاتك بيضاعف الوقت.',
                  '每帧十分钟只是举例，实际可能是两分钟或四十分钟。按十分钟算，750 帧在一台电脑上需要 125 小时，十台则需 12.5 小时。根据您的意见再渲染一遍，时间翻倍。'),
                L('That’s why we ask you to approve still frames first. A change to the light costs one picture then, and 750 later.',
                  'عشان كده بنطلب موافقتك على كادرات ثابتة الأول. تغيير الإضاءة ساعتها بيكلف صورة واحدة، وبعد كده بيكلف 750.',
                  '所以我们会先请您确认静帧。那时改灯光只需重做一幅，之后则是 750 幅。'))
    body += end(L('Plan your 30 seconds', 'خطّط الـ30 ثانية بتوعك', '规划您的 30 秒'), f'type=auto&amp;ref={g}', (GUIDES[0], titles[GUIDES[0]][0]), ('breakdowns', bd))
    page(g, title, lead, body, 'beam.jpg', [article(g, title, lead, 'beam.jpg'), crumbs([groot, (g, title)])])
