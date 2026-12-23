#!/usr/bin/env python3
"""RASMY multilingual fee sheets and matching website prices.

Use Python 3.10+, PyGObject, Cairo, Pango and Inter, Noto Sans Arabic
and Noto Sans CJK SC fonts. On Debian install python3-gi, libcairo2,
gir1.2-pango-1.0, fonts-inter, fonts-noto-core and fonts-noto-cjk.
For --check, also install PyMuPDF. Change PRICES once, then run python tools/rates.py
from a local copy of the site. Run with --check for read-only verification,
or --pdf-only to replace just the three PDFs. No network or publishing step.
"""
import argparse
import base64
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
PRICES = dict(sprint=1200, first=1000, monthly=900, service=450, concept=800, hero=5000)
CODES = ('sprint', 'monthly', 'service', 'concept', 'hero')
CONTACT = 'https://rasmy.co/#contact'
EMAIL = 'pola@rasmy.co'
DOLLAR = re.compile(r'\$[\d,]+')
FILES = {'en': 'RASMY-Rate-Card.pdf', 'ar': 'RASMY-Rate-Card-AR.pdf',
         'zh': 'RASMY-Rate-Card-ZH.pdf'}


def fee(key):
    value = PRICES[key]
    if type(value) is not int or value <= 0:
        raise ValueError(f"Expected a positive whole USD amount for {key}")
    return f"${value:,}"


def sync_homepage(html):
    """Support explicit rate markers or the original, verified package structure."""
    marked = re.compile(
        r'(<[a-z0-9]+\b[^>]*\bdata-rate=["\'](\w+)["\'][^>]*>\s*)\$[\d,]+(?=\s*</)',
        re.I,
    )
    if 'data-rate=' in html:
        keys = [m[2] for m in marked.finditer(html)]
        if sorted(keys) != sorted(PRICES):
            raise ValueError('Expected one price marker per fee. Found ' + repr(keys))
        return marked.sub(lambda m: m[1] + fee(m[2]), html)

    package = re.search(r'<section\b[^>]*\bid=["\']packages["\'][^>]*>.*?</section>', html, re.S | re.I)
    if not package:
        raise ValueError('Missing packages section. Add the six data-rate markers.')
    section = package[0]
    prices = list(DOLLAR.finditer(section))
    names = ['Product Film Sprint', 'First collaboration', 'Social Content Monthly',
             'Cairo × China Production Service', 'AI Concept Film', 'Hero']
    if len(prices) != len(names):
        raise ValueError('Expected six USD prices in the packages section.')
    pos = 0
    for label, amount in zip(names, prices):
        if label.lower() not in section[pos:amount.start()].lower():
            raise ValueError(f'Unexpected order at {label}. Use explicit data-rate markers.')
        pos = amount.end()
    keys = iter(PRICES)
    return html[:package.start()] + DOLLAR.sub(lambda _: fee(next(keys)), section) + html[package.end():]


COPY = {
    'en': (
        'Production fees', 'Egypt & China', 'Indicative fees in USD. Your written quote confirms the scope, availability and schedule.',
        [
            ('Product Film Sprint', 'One shoot day of up to 10 hours in a studio or at one location. One 30–45s film (16:9) and three vertical edits (9:16), with grading, sound design and licensed music. Target delivery in 7 working days, confirmed in your quote.', 'First collaboration'),
            ('Social Content Monthly', 'One shoot day and six ready-to-publish short videos each month, including a content plan and scripts. Three-month commitment.', 'per month'),
            ('Cairo × China Production Service', 'Local coordination in Egypt or China for locations, permits, crew, gear, logistics and translation. Director or cinematographer on request. Crew and gear billed at cost.', 'per day'),
            ('AI Concept Film', 'A director-led, AI-assisted concept film of 20–40 seconds, or a full campaign storyboard and previsualization.', 'per concept'),
            ('Hero Commercial', 'A custom campaign production with multiple shoot days, cast, locations and a full crew. We prepare a quote from your brief.', 'per project'),
        ],
        'From', 'Payment & usage',
        [
            'Production fees are due 60% on signing, 20% before the shoot and 20% before final delivery. Two revision rounds are included. We release final files and agreed usage rights after full payment.',
            'Third-party costs such as crew, cast, locations, permits and media are quoted separately at cost and paid 100% upfront. Fees exclude VAT and travel beyond Greater Cairo or Shanghai. Local-currency payments use the exchange rate on the payment date.',
        ], 'Send a brief',
    ),
    'ar': (
        'أسعار الإنتاج', 'مصر والصين', 'الأسعار استرشادية بالدولار الأمريكي. نؤكد نطاق العمل والتوافر والجدول الزمني في عرض السعر المكتوب.',
        [
            ('فيلم منتج', 'يوم تصوير حتى 10 ساعات في استوديو أو موقع واحد. فيلم مدته من 30 إلى 45 ثانية (16:9) وثلاث نسخ رأسية (9:16) مع تصحيح الألوان وتصميم الصوت وموسيقى مرخّصة. نستهدف التسليم خلال 7 أيام عمل ونؤكد الموعد في عرض السعر.', 'لأول تعاون'),
            ('محتوى شهري للمنصات', 'يوم تصوير و6 مقاطع قصيرة جاهزة للنشر كل شهر، مع خطة محتوى ونصوص. مدة التعاقد ثلاثة أشهر.', 'شهريًا'),
            ('خدمات الإنتاج في مصر والصين', 'تنسيق المواقع والتصاريح والطاقم والمعدات والنقل والترجمة. يتوفر مخرج أو مدير تصوير عند الطلب. تُضاف أجور الطاقم والمعدات بالتكلفة الفعلية.', 'لليوم'),
            ('فيلم تصوّري بالذكاء الاصطناعي', 'فيلم مدته من 20 إلى 40 ثانية بإشراف مخرج وباستخدام أدوات الذكاء الاصطناعي، أو لوحة مشاهد كاملة وتصوّر بصري مسبق للحملة.', 'للفكرة'),
            ('إعلان رئيسي', 'إنتاج حملة على مدار عدة أيام تصوير، مع ممثلين ومواقع وطاقم كامل. نعدّ عرض سعر مخصصًا وفق متطلبات المشروع.', 'للمشروع'),
        ],
        'من', 'السداد وحقوق الاستخدام',
        [
            'نحصّل 60% من أتعاب الإنتاج عند التوقيع و20% قبل التصوير و20% قبل التسليم النهائي. تشمل الأتعاب جولتين من التعديلات. نسلّم الملفات النهائية وحقوق الاستخدام المتفق عليها بعد سداد كامل المبلغ.',
            'نعرض تكاليف الغير، مثل الطاقم والممثلين والمواقع والتصاريح والإعلام، منفصلة بالتكلفة الفعلية وتُسدّد 100% مقدمًا. الأسعار لا تشمل ضريبة القيمة المضافة ولا السفر خارج القاهرة الكبرى أو شنغهاي. عند السداد بالعملة المحلية يُطبَّق سعر الصرف يوم الدفع.',
        ], 'أرسل تفاصيل مشروعك',
    ),
    'zh': (
        '影视制作报价', '埃及与中国', '以下为美元参考价。具体服务范围、档期及交付时间以书面报价为准。',
        [
            ('产品短片', '在摄影棚或单一场地拍摄一天，最长 10 小时。交付一支 30–45 秒的横版主片（16:9）及三支竖版短片（9:16），含调色、声音设计及授权音乐。预计 7 个工作日内交付，具体时间以书面报价为准。', '首次合作'),
            ('社交媒体月度内容', '每月拍摄一天，交付六支可直接发布的短视频，含月度内容策划和脚本。合约期为三个月。', '每月'),
            ('埃及与中国本地制片服务', '协调场地、许可、人员、器材、后勤及翻译。可按需安排导演或摄影指导。人员及器材费用按实际成本另计。', '每天'),
            ('AI 概念短片', '由导演主导，借助 AI 制作一支 20–40 秒的概念短片，或为整套广告方案制作完整分镜及动态预演。', '每个创意'),
            ('品牌广告主片', '多日拍摄，安排演员、场地及完整制作团队。根据项目需求单独报价。', '每个项目'),
        ],
        '起', '付款与使用权',
        [
            '制作费分三期支付，签约时支付 60%，开拍前支付 20%，最终交付前支付余款 20%。报价含两轮修改。全款结清后交付最终文件及双方约定的使用权。',
            '第三方费用（如摄制人员、演员、场地、许可及媒体费用）按实际成本单独报价，须 100% 预付。报价不含增值税及大开罗地区或上海市以外的差旅费。使用当地货币付款时，按付款当日汇率折算。',
        ], '提交项目需求',
    ),
}


def create_card(lang):
    """Shape RTL and CJK text with Pango and embed subset fonts with Cairo."""
    import io
    import ctypes as ct
    import gi
    gi.require_version('Pango', '1.0')
    gi.require_version('PangoCairo', '1.0')
    from gi.repository import Pango, PangoCairo

    heading, region, intro, offers, starting, terms, payment, call = COPY[lang]
    stream = io.BytesIO()
    # Native PangoCairo keeps Arabic shaping and font subsetting available
    # even on Debian systems that ship GI without the Python Cairo bridge.
    lib = ct.CDLL('libcairo.so.2')
    pc = ct.CDLL('libpangocairo-1.0.so.0')
    P, D, S, I = ct.c_void_p, ct.c_double, ct.c_char_p, ct.c_int
    writer = ct.CFUNCTYPE(I, P, P, ct.c_uint)
    @writer
    def write(_, buffer, count):
        stream.write(ct.string_at(buffer, count))
        return 0
    def bind(fn, result, *args):
        fn.restype, fn.argtypes = result, args
        return fn
    surface = bind(lib.cairo_pdf_surface_create_for_stream, P, writer, P, D, D)(write, None, 595.28, 841.89)
    meta = bind(lib.cairo_pdf_surface_set_metadata, None, P, I, S)
    meta(surface, 0, ('RASMY | ' + heading).encode())
    meta(surface, 1, b'RASMY')
    c = bind(lib.cairo_create, P, P)(surface)
    rgb = bind(lib.cairo_set_source_rgb, None, P, D, D, D)
    move = bind(lib.cairo_move_to, None, P, D, D)
    show = bind(pc.pango_cairo_show_layout, None, P, P)
    begin = bind(lib.cairo_tag_begin, None, P, S, S)
    end_tag = bind(lib.cairo_tag_end, None, P, S)
    rect = bind(lib.cairo_rectangle, None, P, D, D, D, D)
    fill_rect = bind(lib.cairo_fill, None, P)
    fontmap = PangoCairo.FontMap.get_default()
    def color(value):
        rgb(c, *(v / 255 for v in bytes.fromhex(value)))
    ink, blue, gray = '151619', '154ccd', '414650'
    color('f7f6f2')
    bind(lib.cairo_paint, None, P)(c)
    rtl = lang == 'ar'
    family = {'ar': 'Noto Sans Arabic', 'zh': 'Noto Sans CJK SC', 'en': 'Inter'}[lang]

    def text(x, y, width, string, size, bold=False, fill=ink, end=False, latin=False,
             link=None, measure=False):
        left = 38 + (519 - width - x if rtl else x)
        layout = Pango.Layout.new(fontmap.create_context())
        layout.set_auto_dir(False)
        layout.get_context().set_base_dir(Pango.Direction.RTL if rtl and not latin else Pango.Direction.LTR)
        layout.set_alignment(Pango.Alignment.RIGHT if rtl != end else Pango.Alignment.LEFT)
        layout.set_width(int(width * Pango.SCALE))
        font = Pango.FontDescription()
        font.set_family('Inter' if latin else family)
        font.set_absolute_size((size + (0.75 if lang == "zh" and bold and not latin else 0)) * Pango.SCALE)
        font.set_weight(Pango.Weight.BOLD if bold and (lang != "zh" or latin) else Pango.Weight.NORMAL)
        layout.set_font_description(font)
        layout.set_text(string, -1)
        layout.set_wrap(Pango.WrapMode.WORD_CHAR)
        layout.set_spacing(int((0 if rtl else 1.5) * Pango.SCALE))
        if layout.get_unknown_glyphs_count():
            raise ValueError(f'Missing glyph in {string}')
        height = layout.get_size()[1] / Pango.SCALE
        if not measure:
            if link:
                begin(c, b'Link', ("uri='" + link + "'").encode())
            move(c, left, y)
            color(fill)
            show(c, hash(layout))
            if link:
                end_tag(c, b'Link')
        return height

    def rule(y, heavy=False):
        color(ink if heavy else 'bfc2c3')
        rect(c, 38, y, 519, 1.1 if heavy else 0.6)
        fill_rect(c)

    text(0, 27, 140, 'RASMY', 20, True, latin=True)
    text(290, 31, 229, region, 10.5, True, end=True)
    rule(61, True)
    text(0, 66 if rtl else 72, 420, heading, 31, True)
    text(430, 88, 89, 'USD', 12, True, blue, end=True, latin=True)
    intro_end = 115 + text(0, 115, 519, intro, 10, fill=gray)
    intro_end += 3 + text(0, intro_end + 3, 519, 'Pola Raafat Rasmy Gindy   /   Camera Crew   /   Fountain of Youth   /   Apple TV+', 9, True, blue, latin=True, link='https://tv.apple.com/us/movie/fountain-of-youth/umc.cmc.z5xrwbjg3gergiowhrzg61tq')
    rule(max(intro_end + 11, 146), True)

    psize = {'en': 10.0, 'ar': 9.5, 'zh': 10.5}[lang]
    tsize = {'en': 9.45, 'ar': 9.0, 'zh': 10.0}[lang]
    heights = [text(0, 0, 519, t, tsize, measure=True) for t in payment]
    bottom = 775 - sum(heights) - 41
    start = max(intro_end + 11, 146)
    spaces = []
    for i, (name, description, unit) in enumerate(offers):
        h1 = text(30, 0, 375, name, 13, True, measure=True)
        h2 = text(30, 0, 375, description, psize, measure=True)
        spaces.append(max(h1 + h2 + 3, 62 if i == 0 else 52))
    padding = (bottom - start - sum(spaces)) / 10
    if padding < 3:
        raise ValueError(f'{lang} page too full. Shorten the text or adjust the widths.')
    y = start
    for i, (key, (name, description, unit)) in enumerate(zip(CODES, offers, strict=True)):
        row = y + padding
        text(0, row + 3, 26, f'0{i+1}', 9.5, True, blue, latin=True)
        h = text(30, row, 375, name, 13, True)
        text(30, row+h+3, 375, description, psize, fill=gray)
        amount = fee(key)
        if i >= 2 and lang == 'zh':
            text(408, row, 94, amount, 16.2, True, blue, end=True, latin=True)
            text(502, row+2, 17, starting, 11.5, True, blue, end=True)
        else:
            if i >= 2 and rtl:
                unit = 'سعر البداية ' + unit
            if i >= 2 and lang == 'en':
                amount = 'From ' + amount
            text(408, row, 111, amount, 14.4 if i >= 2 and not rtl else 16.2, True, blue,
                 end=True, latin=True)
        label_height = text(411, row+23, 108, unit, 9.1, fill=gray, end=True)
        if i == 0:
            text(411, row+label_height+25, 108, fee('first'), 11, True, end=True, latin=True)
        y += spaces[i] + padding*2
        rule(y, i == 4)

    y = bottom + 9
    y += text(0, y, 519, terms, 11.5, True) + 4
    for para in payment:
        y += text(0, y, 519, para, tsize, fill=gray) + 4
    if y > 787:
        raise ValueError('Payment terms too long')
    rule(789, True)
    text(0, 799, 250, call, 11, True, blue, link=CONTACT)
    text(260, 799, 259, EMAIL, 11, True, blue, end=True, latin=True, link='mailto:' + EMAIL)
    bind(lib.cairo_show_page, None, P)(c)
    bind(lib.cairo_destroy, None, P)(c)
    bind(lib.cairo_surface_finish, None, P)(surface)
    bind(lib.cairo_surface_destroy, None, P)(surface)
    return stream.getvalue()


def create_cards():
    import sys
    import subprocess
    try:
        import gi
    except ImportError:
        system = Path('/usr/bin/python3')
        if not system.exists() or system.samefile(sys.executable):
            raise
        return {name: subprocess.check_output([str(system), '-B', __file__, '--render', lang])
                for lang, name in FILES.items()}
    return {name: create_card(lang) for lang, name in FILES.items()}


def verify_pdf(data, lang):
    import fitz
    with fitz.open(stream=data, filetype='pdf') as doc:
        if len(doc) != 1 or abs(doc[0].rect.height - 842) > 2:
            raise ValueError(f'{lang} needs one A4 page')
        page = doc[0]
        urls = {link.get('uri') for link in page.get_links()}
        if not {CONTACT, 'mailto:' + EMAIL} <= urls:
            raise ValueError(f'{lang} links incomplete')
        text = page.get_text().replace(' ', '')
        if any(fee(key) not in text for key in PRICES):
            raise ValueError(f'{lang} price mismatch')
        if '\ufffd' in text:
            raise ValueError(f'{lang} missing font glyph')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument('--check', action='store_true')
    flags.add_argument('--pdf-only', action='store_true')
    flags.add_argument('--render', choices=list(FILES), help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.render:
        import sys
        sys.stdout.buffer.write(create_card(args.render))
        return
    homepage = ROOT / 'index.html'
    if not args.pdf_only:
        original = homepage.read_bytes().decode('utf-8')
        updated = sync_homepage(original)
    if args.check:
        if original != updated:
            raise ValueError('Homepage prices out of date')
        for lang, filename in FILES.items():
            verify_pdf((ROOT / filename).read_bytes(), lang)
        print("Six fees match the homepage and all three one-page PDFs.")
        return
    cards = create_cards()
    for filename, data in cards.items():
        (ROOT / filename).write_bytes(data)
        print(filename, len(data), 'bytes')
    if not args.pdf_only and updated != original:
        homepage.write_bytes(updated.encode('utf-8'))
        print('Updated index.html')


if __name__ == '__main__':
    main()
