"""Build the static trilingual site. Python 3.10+ standard library."""
from pathlib import Path
from html import escape as e
import json, re
from rates import fee
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'tools'/'pages'
BASE='https://rasmy.co'
CREDIT='Pola Raafat Rasmy Gindy'
APPLE='https://tv.apple.com/us/movie/fountain-of-youth/umc.cmc.z5xrwbjg3gergiowhrzg61tq'
posters=[
('fendi','1245760961','fendi-card.webp',1,False),
('haval-h6','1075681105','haval-card.webp',0,True),
('shkoon','894736178','shkoon.webp',2,False),
('quanzhou','1151608525','6月19日-20日游览泉州.webp',3,False),
('dar-global','1245761454','trump-card.webp',1,False),
('cherry-on-top','1213769475','cherry-card.webp',2,True),
('jolion','1075680719','jolion-card.webp',0,True),
('morshedy','937385349','morshedy.webp',1,False),
('club-s','1151604931','clubs-card.webp',1,True),
('rasha-pasha','1151604845','rashapasha-card.webp',2,True),
('villa-kavali','908109525','kavali-card.webp',1,True),
('golf','1086692663','golf-card.webp',1,True)]
films=json.loads((DATA/'films.json').read_text())
ZH=json.loads((DATA/'zh.json').read_text())
def L(en,ar,zh=None):
 if arabic:return ar
 if chinese:return zh if zh is not None else ZH[en]
 return en
def route(name,code=None):
 return ('/'+(code or locale)+'/' if (code or locale)!='en' else '/')+('' if name=='index' else name+'.html')
def tag(text):return f'<span class="tag">{text}</span>'
def link(name,label,cl='line',tail=''):
 return f'<a class="{cl}" href="{route(name)}{tail}">{label} <span class="arrow" aria-hidden="true">↗</span></a>'
def brief(key='other',label=None,cl='solid'):
 return link('contact',label or L('Start a project','ابدأ مشروعك'),cl,'?type='+key)
def img(name,alt='',cl='',eager=False):
 attr='fetchpriority="high"' if eager else 'loading="lazy"'
 return f'<img class="{cl}" src="/{name}" alt="{e(alt)}" {attr} decoding="async">'
def mark():
 return '<img class="logo" src="/'+L('RASMY','Rasmy-AR','RASMY')+'.svg" alt="'+L('RASMY','رسمي','RASMY')+'">'
def languages(name):
 languages=[('en','EN','English'),('ar','ع','العربية'),('zh','中','简体中文')]
 return '<div class="locales">'+''.join(f'<a class="loc" data-locale lang="{code}" aria-label="{label}" href="{route(name,code)}"'+(' aria-current="true"' if code==locale else '')+'>'+('عربي' if code=='ar' else '中文' if code=='zh' else 'EN')+'</a>' for code,short,label in languages)+'</div>'
def nav(name):
 links=''.join(f'<a href="{route(k)}"'+(' aria-current="page"' if k==name else '')+'>'+v+'</a>' for k,v in NAV)
 return f'''<a class="skip" href="#main">{L('Skip to content','تخطَّ إلى المحتوى')}</a>
 <header class="head"><a class="brand" href="{route('index')}" aria-label="{L('RASMY home','رسمي الرئيسية')}">{mark()}</a>
 <nav id="nav" aria-label="{L('Main navigation','القائمة الرئيسية')}">{links}<a class="navbrief" href="{route('contact')}">{L('Start a project','ابدأ مشروعك')} ↗</a></nav>
 <div class="navend">{languages(name)}
 {link('contact',L('Start a project','ابدأ مشروعك'),'ncta')}<button type="button" id="menu" aria-controls="nav" aria-expanded="false">{L('Menu','القائمة')} <i></i></button></div></header>'''
def foot(name):
 links=''.join(f'<a href="{route(k)}">{v}</a>' for k,v in NAV+[('contact',L('Project brief','طلب مشروع')),('privacy',L('Privacy','الخصوصية'))])
 return f'''<footer id="contact"><div class="frow"><div>{tag(L('NEW PROJECTS','مشروعات جديدة'))}<h2><a href="{route('contact')}">{L('Talk to Pola','اتكلم مع بولا')} <span class="arrow">↗</span></a></h2></div>
 <div class="channels"><a dir="ltr" href="mailto:pola@rasmy.co">pola@rasmy.co</a><a href="https://wa.me/201222207815">WhatsApp &nbsp; <bdi>+20 122 220 7815</bdi></a></div></div>
 <div class="fnav">{links}</div><div class="bottom"><a href="{route('index')}">{mark()}</a><span>© 2026 RASMY</span><a href="https://vimeo.com/polarasmy">Vimeo ↗</a><a href="https://www.instagram.com/polarasmy/">Instagram ↗</a><a href="https://www.behance.net/PolaRasmy">Behance ↗</a><a href="https://www.linkedin.com/in/polarasmy">LinkedIn ↗</a><a rel="nofollow" href="/jarvis/">{L('Team login','دخول الفريق')}</a></div></footer>'''
def page(name,title,desc,body,og='section1-image.webp',dark=False,extra=''):
 lang=L('en','ar','zh-Hans'); url=BASE+route(name)
 meta={'@context':'https://schema.org','@type':'Organization','name':'RASMY','alternateName':'رسمي','url':BASE+'/','email':'pola@rasmy.co','sameAs':['https://vimeo.com/polarasmy','https://www.instagram.com/polarasmy/'],'founder':{'@type':'Person','name':'Pola Rasmy','alternateName':CREDIT,'jobTitle':'Founder and Director'}}
 doc=f'''<!doctype html>
<html lang="{lang}" dir="{L('ltr','rtl','ltr')}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} — {L('RASMY','رسمي','RASMY')}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{BASE+route(name,"en")}"><link rel="alternate" hreflang="ar" href="{BASE+route(name,"ar")}"><link rel="alternate" hreflang="zh-Hans" href="{BASE+route(name,"zh")}"><link rel="alternate" hreflang="x-default" href="{BASE+route(name,"en")}">
<meta name="theme-color" content="#10100f"><meta property="og:type" content="website"><meta property="og:site_name" content="RASMY"><meta property="og:title" content="{e(title)} — RASMY"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/signature.svg" type="image/svg+xml"><link rel="preload" as="font" href="/fonts/inter-latin.woff2" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/studio.css?v=4"><script defer src="/studio.js?v=4"></script>{extra}
<script type="application/ld+json">{json.dumps(meta,ensure_ascii=False)}</script>
</head><body class="{'overlay' if dark else 'inside'} {name}">{nav(name)}<main id="main" tabindex="-1">{body}</main>{foot(name)}</body></html>'''
 for symbol,cls in [('↗','out'),('→','right'),('←','left'),('↓','down')]:
  doc=doc.replace(symbol,'<span class="icon '+cls+'" aria-hidden="true"></span>')
 dest=ROOT/(locale if locale!='en' else '')/(name+'.html')
 dest.parent.mkdir(exist_ok=True);dest.write_text(doc);urls.append(url)
def category(n):
 return [L('Automotive','سيارات'),L('Architecture','عمارة وعقارات'),L('Culture & brands','ثقافة وعلامات تجارية'),L('Destinations','وجهات')][n]
def card(i):
 slug,id,poster,cat,port=posters[i]; d=films[id]
 return f'''<a class="tile" data-cat="{cat}" href="{route(slug)}"><div class="tilepic">{img(poster,d['frame_'+locale])}<span class="corner">{L('View film','شاهد الفيلم')} ↗</span></div>
 <div class="tilecap"><h3 dir="auto">{e(d['title'])}</h3><span>{category(cat)}</span></div></a>'''
def grid(ids):return ''.join(card(i) for i in ids)
def sectiontitle(title,linkto=None):return f'<div class="sectiontitle"><h2>{title}</h2>{link(*linkto) if linkto else ""}</div>'
def credit():
 return f'''<article class="credit">{img('fountainofyouth.webp','Fountain of Youth')}<div class="creditcopy">{tag(L("Founder credit  /  Apple TV+","من أعمال المؤسس  /  Apple TV+"))}<h2 dir="ltr">Fountain<br><em>of Youth</em></h2><p><bdi>{CREDIT}</bdi><br><bdi>Camera Crew</bdi> · 2025</p>{link('fountain-of-youth',L('Film credit','تفاصيل المشاركة'))}</div></article>'''
def intro(k,title,para):
 return f'<div class="intro"><div>{tag(k)}<h1>{title}</h1></div><p>{para}</p></div>'
def service_rows():
 return '<div class="servrows">'+''.join(f'<a href="{route(s[0])}"><small>0{i+1}</small><strong>{s[1]}</strong><span>{s[2]}</span><b class="arrow">↗</b></a>' for i,s in enumerate(SERV))+'</div>'
def home():
 frames=[('section1-image.webp',L('Behind the camera','خلف الكاميرا'),'about'),('shkoon.webp','Shkoon','shkoon'),('haval-card.webp','HAVAL H6 HEV','haval-h6'),('fendi-card.webp','Fendi','fendi')]
 gallery=''.join(f'<div class="scene {"current" if i==0 else ""}" aria-hidden="true">{img(f[0],"","",i==0)}</div>' for i,f in enumerate(frames))
 track=''.join(f'<button type="button" class="thumb" data-title="{f[1]}" data-href="{route(f[2])}" aria-pressed="{str(i==0).lower()}" aria-label="{L("Show image","عرض صورة")} {i+1}">{img(f[0])}</button>' for i,f in enumerate(frames))
 body=f'''<section class="hero">{gallery}<div class="veil"></div><div class="hero-copy">
 {tag(L('Independent film studio','استوديو إنتاج سينمائي مستقل'))}<h1>{L('Films for brands.<br><em>Egypt &amp; China.</em>','أفلام للعلامات التجارية<br><em>في مصر والصين</em>')}</h1>
 <div class="heroactions"><a class="solid" href="{route('works')}">{L('Explore films','شوف الأفلام')} <span class="arrow">↗</span></a>
 {link('services',L('Production services','خدمات الإنتاج'))}</div></div>
 <div class="herobar"><a class="quickcredit" href="{route('fountain-of-youth')}">{img("fountainofyouth.webp")}<span><small>{L('FOUNDER CREDIT','مشاركة المؤسس')} &nbsp; / &nbsp; <bdi>APPLE TV+</bdi></small><b><bdi>Fountain of Youth</bdi> ↗</b><span><bdi>{CREDIT}</bdi> · <bdi>Camera Crew</bdi></span></span></a>
 <div class="showcase"><a id="frame-title" href="{route('about')}" aria-live="polite">{frames[0][1]} ↗</a><div class="thumbs">{track}</div></div></div></section>
 <section class="wrap" id="work">{sectiontitle(L('Selected films','أفلام مختارة'),('works',L('All 12 films','كل الأفلام الـ١٢')))}
 <div class="tiles picks">{grid([4,1,2,0])}</div></section>
 <section class="paper wrap" id="process">{tag(L("THE STUDIO","الاستوديو"))}<div class="manifest"><h2>{L('From the first idea<br>to the <em>final cut.</em>','من الفكرة الأولى<br>لحد <em>آخر كادر</em>')}</h2>
 <div><p>{L("Pola Rasmy directs films for cars, places and products. Bring a launch date, a rough script or a location. We’ll shape the treatment, put together a local crew and deliver the cuts for each screen.","بولا رسمي بيخرج أفلام للسيارات والوجهات والمنتجات. ابعت معاد الإطلاق، أو سيناريو مبدئي، أو مكان التصوير. بنطوّر المعالجة، ونختار فريق التنفيذ، ونسلّم نسخة لكل شاشة.")}</p>{link('about',L('Meet the studio','اتعرف على الاستوديو'))}</div></div>
 {service_rows()}<div class="rowsep">{link('rates',L('Explore production fees','أسعار الإنتاج'))}{link('lab',L('Visit the AI lab','تجارب الذكاء الاصطناعي'))}</div></section>
 {credit()}'''
 page('index',L('Film direction and production in Egypt and China','إخراج وإنتاج أفلام في مصر والصين'),L('Discover work by Pola Rasmy, explore services and plan a commercial shoot in Egypt or China.','أفلام بولا رسمي وخدمات الإخراج والإنتاج وأسعار تصوير الحملات في مصر والصين.'),body,dark=True)
def archive():
 title=L('Film archive','أرشيف الأفلام')
 body=intro('01 — 12',title,L("Selected films from Pola Rasmy’s archive. His role varies by project. Open any film for a closer look or watch it directly on Vimeo.","مختارات من أرشيف بولا رسمي. دوره بيختلف من عمل للتاني. اختار فيلم عشان تشوف تفاصيله أو افتحه مباشرة على Vimeo."))
 body+='<div class="filters" role="group" aria-label="'+L('Filter films','تصفية الأفلام')+'">'+''.join(f'<button type="button" data-filter="{i}" aria-pressed="{str(i==-1).lower()}">{L("All films","كل الأفلام") if i==-1 else category(i)}</button>' for i in range(-1,4))+'</div>'
 body+='<section class="tiles filmgrid">'+grid(range(12))+'</section>'
 page('works',title,L("Twelve films from Pola Rasmy’s archive, spanning cars, architecture, culture and destinations.","١٢ فيلم من أرشيف بولا رسمي في السيارات والعمارة والثقافة والوجهات."),body+credit(),'shkoon.webp')
def film(i):
 slug,id,poster,cat,port=posters[i];d=films[id];title=e(d['title']);direc=L('Vertical','رأسي','竖版') if port else L('Landscape','أفقي','横版')
 desc=d[locale];kind=['auto','place','film','place'][cat]
 more=[j for j,r in enumerate(posters) if j!=i and r[3]==cat]+[(i+1)%12,(i+2)%12]
 body=f'''<div class="filmhead"><a href="{route('works')}">{L('← All films','كل الأفلام →')}</a><span>{category(cat)} &nbsp; / &nbsp; {direc}</span></div>
 <div class="ftitle"><h1 dir="auto">{title}</h1><a class="line" href="https://vimeo.com/{id}" target="_blank" rel="noopener">{L('Watch on Vimeo','شاهد على Vimeo')} ↗</a></div>
 <div class="stage {'portrait' if port else ''}"><button class="play" type="button" data-vimeo="{id}" aria-label="{L('Play','شغّل')} {title}">{img(poster,d['frame_'+locale],'',True)}<span class="playcircle"><i></i></span></button></div>
 <div class="playhint"><span>{L('Playing here loads Vimeo.','التشغيل هنا بيحمّل مشغّل Vimeo.')}</span><a href="https://vimeo.com/{id}" target="_blank" rel="noopener">{L('Open directly on Vimeo','افتح الفيديو مباشرة على Vimeo')} ↗</a></div>
 <section class="manifest filmnote"><div>{tag(L("FRAME NOTES","عن الكادر"))}<p>{e(desc)}</p></div><div>{tag(L("POLA RASMY  /  ARCHIVE","أرشيف بولا رسمي"))}<p>{L('Planning a similar shoot? Include this title as a reference when you send your brief.','بتحضّر لتصوير شبيه؟ ضيف اسم الفيلم كمرجع في طلبك.')}</p>{brief(kind)}</div></section>
 <section class="wrap more">{sectiontitle(L('More films','أفلام تانية'),('works',L('Film archive','الأرشيف')))}<div class="tiles">{grid(list(dict.fromkeys(more))[:2])}</div></section>'''
 page(slug,title+' · '+category(cat),desc,body,poster)
def services():
 global SERV
 SERV=[
 ('commercials',L('Product & automotive','المنتجات والسيارات','产品与汽车'),L('Launch films and cutdowns','أفلام إطلاق ونسخ قصيرة','新品发布片与短版剪辑'),'auto','haval-card.webp',
 L('Start with one product detail. Plan how light, movement and the final reveal will make it visible on a phone as well as a large screen.','نبدأ بتفصيلة واحدة في المنتج. نختار الإضاءة والحركة وتوقيت ظهوره عشان التفصيلة تفضل واضحة على الموبايل والشاشة الكبيرة.','从一个产品细节开始，安排光线、运动和揭晓时机，让它在手机和大屏上都清晰可见。'),
 L('Send the model or product, approved claims, launch date, available locations and any restrictions on road or studio use.','ابعت الموديل أو المنتج، والمواصفات المعتمدة، وموعد الإطلاق، والأماكن المتاحة، وأي قيود على التصوير.','请提供车型或产品、已获批准的卖点、上市日期、可用场地及道路或影棚拍摄限制。'),[1,6]),
 ('destinations',L('Places & hospitality','الوجهات والضيافة','目的地与酒店'),L('Hotels, architecture and travel','فنادق وعمارة وسفر','酒店、建筑与旅行'),'place','fendi-card.webp',
 L('A place can be introduced through a guest’s first walk, the light in a room or the change from day to night. We build the shoot around access and operating hours.','ممكن نحكي عن المكان من أول مشوار للضيف، أو النور جوه الأوضة، أو لحظة انتقال النهار لليل. بنرتب التصوير على حسب جاهزية الموقع ومواعيد التشغيل.','可以从客人的第一段路、房间里的光线或昼夜交替讲起。拍摄计划会配合现场开放时间和运营安排。'),
 L('Share the spaces cleared for filming, opening window, access times, guest privacy rules and the booking action you want viewers to take.','حدد المساحات الجاهزة، وموعد الافتتاح المتوقع، وساعات الدخول، وقواعد خصوصية الضيوف، وخطوة الحجز المطلوبة.','请提供可拍摄空间、预计开业时间、进场时段、住客隐私要求和预订目标。'),[0,10]),
 ('social',L('Social content','محتوى المنصات','社交媒体内容'),L('Scripts, shoots and vertical edits','كتابة وتصوير ومونتاج رأسي','脚本、拍摄与竖屏剪辑'),'social','cherry-card.webp',
 L('Plan six short films around one shoot day. Each starts with one audience question and ends with a specific action, from saving an idea to booking a visit.','بنخطط لستة فيديوهات من يوم تصوير واحد. كل فيديو بيبدأ بسؤال عند الجمهور وبينتهي بخطوة واضحة، زي حفظ الفكرة أو حجز زيارة.','围绕一天拍摄策划六条短片。每条从受众关心的一个问题切入，引导观众收藏内容或预约到访。'),
 L('Send the channels, audience, posting dates and offers. The production plan covers scripts and edits. Publishing, moderation and paid media need separate scopes.','ابعت المنصات والجمهور ومواعيد النشر والعروض. خطة الإنتاج تشمل النصوص والمونتاج. النشر والردود والإعلانات الممولة لكل منها اتفاق منفصل.','请提供平台、受众、发布日期和活动信息。制作方案包括脚本及剪辑。账号发布、互动管理与广告投放另行约定。'),[5,9]),
 ('production',L('Egypt & China','الإنتاج في مصر والصين','埃及与中国制片'),L('Local production support','تنسيق الإنتاج المحلي','本地制片支持'),'services','cairo.webp',
 L('We coordinate location options, local crew, equipment, translation and logistics. The quote separates coordination fees from supplier costs.','بننسّق المواقع وفريق التصوير والمعدات والترجمة والتنقلات. عرض السعر بيفصل أتعاب التنسيق عن تكلفة الموردين.','我们协调场地、当地团队、设备、翻译及交通，并在报价中分列制片服务费和供应商成本。'),
 L('Share the city, shoot dates, crew size, equipment list and intended usage. Access, permits and crew availability are confirmed before booking.','ابعت المدينة وتواريخ التصوير وحجم الفريق والمعدات والاستخدام. بنأكد الدخول والتصاريح وتوافر الفريق قبل الحجز.','请提供城市、拍摄日期、团队规模、设备清单及用途。预订前需确认场地准入、许可和人员档期。'),[3,7]),
 ('lab',L('Creative AI lab','معمل التجارب البصرية','AI 创意实验室'),L('Storyboards and concept films','لوحات مشاهد وأفلام تصوّرية','分镜与概念短片'),'ailab','rasmy-lab-ai-film-001.webp',
 L('Cairo × Shanghai 2050 is an independent AI concept study. A short concept film or a storyboard can help you test visual direction before a location shoot.','القاهرة × شنغهاي ٢٠٥٠ تجربة مستقلة بالذكاء الاصطناعي. ممكن نختبر اتجاه الصورة بفيلم تصوّري قصير أو لوحات مشاهد قبل التصوير.','「开罗 × 上海 2050」是独立的 AI 概念研究。通过概念短片或分镜，可以在实拍前测试视觉方向。'),
 L('Describe the world, reference material you control and any limits on AI. We agree on permitted inputs, disclosure and intended use before development.','اشرح العالم البصري المطلوب والمراجع المسموح باستخدامها وقيود الذكاء الاصطناعي. بنتفق على المواد والإفصاح والاستخدام قبل التنفيذ.','请说明希望呈现的世界、已获授权的参考资料以及 AI 使用限制。制作前先确认可用素材、披露方式及使用范围。'),[])]
 title=L('Services','الخدمات','服务')
 desc=L('Choose a project type, see what to prepare and request a production estimate.','اختار نوع مشروعك، وشوف المطلوب لتجهيز تقدير تكلفة الإنتاج.','选择项目类型，了解准备事项并申请制作估价。')
 body=intro('RASMY  /  01—05',title,desc)+'<div class="servicegrid">'+''.join(f'<a href="{route(key)}">{img(photo)}<small>0{i+1} / {sub}</small><h2>{label} ↗</h2></a>' for i,(key,label,sub,t,photo,*_) in enumerate(SERV))+'</div>'
 page('services',title,desc,body)
 for key,label,sub,t,photo,blurb,ask,ids in SERV:
  body=f'''<section class="cover">{img(photo,label,'',True)}<div>{tag(sub)}<h1>{label}</h1></div></section>
  <section class="wrap detail"><div><h2>{label}</h2><p>{blurb}</p></div><div><h3>{L('What to send','محتاجين إيه منك؟','需要提供的资料')}</h3><p>{ask}</p>{brief(t)} {link('rates',L('Fees','الأسعار','费用'))}</div></section>'''
  if key=='production':body+=f'<div class="cities"><figure>{img("cairo.webp","Cairo")}<figcaption>{L("Cairo","القاهرة","开罗")}</figcaption></figure><figure>{img("shangai.webp","Shanghai")}<figcaption>{L("Shanghai","شنغهاي","上海")}</figcaption></figure></div>'
  if ids:body+='<section class="wrap more">'+sectiontitle(L('From the archive','من الأرشيف','作品选辑'),('works',L('All films','كل الأفلام','全部作品')))+'<div class="tiles">'+grid(ids)+'</div></section>'
  else:body+='<section class="wrap more">'+sectiontitle('Cairo × Shanghai 2050',('services',title))+'</section>'
  page(key,label,blurb,body,photo,True)
def founder():
 title=L('The studio','الاستوديو','工作室')
 a=L('Pola Rasmy leads creative direction and production across Egypt and China, bringing in independent specialists for each brief.','بولا رسمي بيقود الإخراج والإنتاج في مصر والصين، وبيختار لكل مشروع فريق متخصص على حسب طبيعته.','Pola Rasmy 负责埃及和中国项目的创意与制作，并按项目需求组织专业团队。')
 steps=[(L('The brief','الموجز','需求沟通'),L('Define the audience, message, channels and budget.','نحدد الجمهور والرسالة والمنصات والميزانية.','明确受众、信息、渠道及预算。')),(L('Treatment','المعالجة','创意方案'),L('Agree on the visual approach, deliverables and usage rights.','نتفق على اتجاه الصورة والتسليمات وحقوق الاستخدام.','确认视觉方向、交付内容与使用权。')),(L('Production','التصوير','拍摄'),L('Confirm crew, locations and schedule before the shoot.','نراجع الفريق والمواقع والجدول قبل التصوير.','开拍前确认团队、场地与日程。')),(L('Post','المونتاج','后期'),L('Review the edit, grade, sound and versions before delivery.','نراجع المونتاج والألوان والصوت والمقاسات قبل التسليم.','交付前审核剪辑、调色、声音与各版本。'))]
 body=f'''{intro('RASMY  /  '+L('Studio','الاستوديو','工作室'),title,a)}
 <section class="profile">{img("about.webp","Pola Rasmy","",True)}<div>{tag(L("Founder & director","المؤسس والمخرج","创始人兼导演"))}<h2 dir="ltr">Pola Rasmy</h2><p>{L("One creative lead stays with the project, from the first conversation through camera, art direction and the final edit.","من أول مكالمة لحد آخر نسخة، بولا بيتابع اختيارات الصورة والديكور والمونتاج مع فريق المشروع.","从初次沟通、摄影、美术指导到最终剪辑，由同一位创意负责人全程跟进。")}</p>{brief()}</div></section>
 <section class="wrap paper steps">{sectiontitle(L('Working together','مراحل الشغل','合作流程'))}'''+''.join(f'<div><small>0{i+1}</small><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(steps))+'</section>'+credit()
 page('about',title,a,body,'about.webp')
 desc=CREDIT+' · Camera Crew · Fountain of Youth · Apple TV+'
 c=f'''<section class="cover feature">{img("fountainofyouth.webp","Fountain of Youth","",True)}<div>{tag(L('Founder credit','مشاركة المؤسس','创始人个人作品履历')+' / Apple TV+')}<h1 dir="ltr">Fountain of Youth</h1></div></section>
 <section class="wrap detail"><div>{tag(L('Camera department','فريق الكاميرا','摄影组'))}<h2 dir="ltr">{CREDIT}</h2><p dir="ltr">Camera Crew</p></div><div><h3>{L('Directed by Guy Ritchie','إخراج جاي ريتشي','导演 盖·里奇')}</h3><p>Apple Original Films · 2025</p><a class="solid" href="{APPLE}" target="_blank" rel="noopener">{L('Watch on Apple TV','شاهد على Apple TV','在 Apple TV 观看')} ↗</a>{link('about',title)}</div></section>'''
 page('fountain-of-youth','Fountain of Youth · '+CREDIT,desc,c,'fountainofyouth.webp',True)
def rates():
 title=L('Production fees','أسعار الإنتاج','制作费用')
 desc=L('Indicative fees in USD. A written estimate confirms the scope, schedule and external costs. Monthly management, ad spend and full campaigns are quoted separately.','أتعاب تقديرية بالدولار. بنأكد النطاق والجدول والمصاريف الخارجية في عرض مكتوب. إدارة الحسابات والإعلانات والحملات المتكاملة ليها عرض منفصل.','以下为美元参考服务费。具体范围、档期和第三方费用以书面报价为准。账号运营、广告投放及整合营销另行报价。')
 offers=[
 ('sprint','film',L('Product film sprint','فيلم منتج','产品短片'),L('One shoot day up to 10 hours at one location. A 30–45s film plus three vertical cutdowns, colour, sound and licensed music. Target delivery in seven working days, subject to schedule.','يوم تصوير لحد ١٠ ساعات في موقع واحد. فيلم ٣٠–٤٥ ثانية و٣ نسخ رأسية مختصرة، ألوان وصوت وموسيقى مرخصة. التسليم المستهدف ٧ أيام عمل حسب الجدول.','单场地拍摄一天，最多 10 小时。交付 30–45 秒主片及三条竖版短剪，含调色、声音与授权音乐。预计七个工作日内交付，具体以排期为准。'),L('First collaboration','أول تعاون','首次合作')+' '+fee('first')),
 ('monthly','social',L('Social production','إنتاج شهري','社交内容月度制作'),L('One shoot day, content plan, scripts and six ready-to-post reels each month. Three-month term.','يوم تصوير وخطة محتوى ونصوص و٦ ريلز جاهزة للنشر كل شهر. مدة التعاقد ٣ شهور.','每月一天拍摄、内容计划、脚本和六条可发布短视频。合作期三个月。'),L('Per month','شهريًا','每月')),
 ('service','services',L('Local production','تنسيق إنتاج محلي','本地制片'),L('Locations, permits, crew, equipment and translation coordination in Egypt or China. Crew and equipment billed at cost.','تنسيق المواقع والتصاريح والطاقم والمعدات والترجمة في مصر أو الصين. الطاقم والمعدات بالتكلفة.','在埃及或中国协调场地、许可、团队、设备和翻译。团队与设备按实际成本另计。'),L('Per day','لليوم','每天')),
 ('concept','ailab',L('AI concept','تصوّر بالذكاء الاصطناعي','AI 概念短片'),L('A directed 20–40s concept film or a storyboard and previsualisation for one campaign.','فيلم تصوّري ٢٠–٤٠ ثانية، أو لوحة مشاهد مع تصوّر مسبق لحملة واحدة.','20–40 秒概念短片，或单个广告项目的完整分镜与动态预演。'),L('Per concept','للتصور','每个概念')),
 ('hero','film',L('Campaign film','إعلان رئيسي','品牌广告片'),L('A custom film with multiple shoot days, cast and locations. Scope and rights agreed separately.','فيلم لحملة بأيام تصوير متعددة وممثلين ومواقع. النطاق والحقوق حسب الاتفاق.','定制广告片，涉及多日拍摄、演员与多个场地。范围和使用权另议。'),L('Per project','للمشروع','每个项目'))]
 body=intro('USD / '+L('Estimates','أسعار استرشادية','参考报价'),title,desc)+'<div class="rateslist">'
 for key,t,n,d,u in offers:
  start='' if key in ('sprint','monthly') else L('From','من','起价')
  body+=f'<article><div><h2>{n}</h2><p>{d}</p></div><div><small>{start}</small><strong dir="ltr">{fee(key)}</strong><span>{u}</span></div>{brief(t,L("Request estimate","اطلب تقدير","获取估价"),"line")}</article>'
 body+='</div><section class="wrap detail custom"><div>'+tag(L('Custom estimate','عرض مخصّص','定制报价'))+'<h2>'+L('Planning a launch or a full year?','بتجهّز لإطلاق أو خطة سنوية؟','需要新品发布或全年推广方案？')+'</h2></div><div><p>'+L('Share the markets, timing and channels. We’ll estimate the total first, then show our management fee, production and media spend separately. Your plan can include a content calendar, approval dates and reporting.','ابعت لنا الأسواق والمواعيد والمنصات المستهدفة. هنقدّم إجمالي تقديري، وتحته أتعاب الإدارة وتكلفة الإنتاج وميزانية الإعلانات كل بند لوحده. ممكن نضمّن تقويم المحتوى ومواعيد الاعتماد وتقارير الأداء.','请告知目标市场、时间和渠道。我们会先列出预计总额，再分别列明管理服务费、制作成本和广告投放预算。还可按需提供内容日历、审核节点和效果报告。')+'</p>'+brief('other',L('Discuss a campaign','ناقش حملتك معانا','咨询整合营销方案'))+'</div></section>'
 body+='<section class="paper wrap detail"><div><h2>'+L('What’s included','شروط العرض','报价说明')+'</h2><p>'+L('Two revision rounds. Fees are paid 60% at signing, 20% before shooting and 20% before final delivery. Approved third-party costs are separate and paid in full upfront at cost. VAT and travel outside Greater Cairo or Shanghai are excluded. Final files and agreed usage rights follow full payment, subject to licences.','جولتان للتعديلات. الأتعاب ٦٠٪ عند التوقيع و٢٠٪ قبل التصوير و٢٠٪ قبل التسليم النهائي. تكاليف الغير المعتمدة منفصلة وتُدفع بالكامل مقدمًا بالتكلفة. الأسعار تستبعد ضريبة القيمة المضافة والسفر خارج القاهرة الكبرى أو شنغهاي. تسليم النسخ النهائية والحقوق المتفق عليها بعد السداد الكامل وفي حدود التراخيص.','含两轮修改。签约时支付服务费的 60%，拍摄前支付 20%，交付前支付 20%。已确认的第三方费用按成本单列，全额预付。不含增值税及大开罗或上海以外的差旅。付清后交付成片和约定使用权，具体以授权条款为准。')+'</p></div><div><h3>'+L('Download the rate card','حمّل ملف الأسعار','下载报价单')+'</h3><div class="downloads">'+''.join(f'<a class="line" href="/RASMY-Rate-Card{s}.pdf?v=3" download>{a} · PDF ↓</a>' for a,s in [('English',''),('العربية','-AR'),('简体中文','-ZH')])+'</div></div></section>'
 page('rates',title,desc,body)
def contact():
 title=L('Start a project','ابدأ مشروعك','发起项目')
 desc=L('Tell us about the audience, the shoot and the release date. A rough budget is enough, or leave it undecided.','احكيلنا عن الجمهور والتصوير وموعد الإطلاق. تقدير مبدئي للميزانية كفاية، وممكن تسيبها غير محددة.','请告诉我们目标受众、拍摄计划和上线日期。可填写预算范围，也可以选择待定。')
 form=(DATA/('brief'+('' if locale=='en' else '-'+locale)+'.html')).read_text()
 body=intro('RASMY  /  '+L('Enquiries','استفسارات','咨询'),title,desc)+'<section class="contactgrid"><aside><h2 dir="ltr">Pola Rasmy</h2><p><a dir="ltr" href="mailto:pola@rasmy.co">pola@rasmy.co</a><br><a dir="ltr" href="https://wa.me/201222207815">+20 122 220 7815 ↗</a></p>'+link('privacy',L('How we use your details','استخدام البيانات','隐私说明'))+'</aside>'+form+'</section>'
 page('contact',title,desc,body,extra='<script defer src="/brief.js?v=4"></script>')
 title=L('Privacy','الخصوصية','隐私说明')
 desc=L('How RASMY handles your project brief.','إزاي رسمي بتتعامل مع بيانات مشروعك.','RASMY 如何处理项目需求信息。')
 paras=[
 L('Submitting a brief sends the details you enter, your consent and a request identifier to our private project system, hosted with Vercel and Turso. We use them to review the project and reply. Please leave out sensitive personal details and passwords.','لما تبعت الطلب، التفاصيل اللي كتبتها وموافقتك ومعرّف الطلب بيوصلوا لنظامنا الخاص لإدارة المشروعات، المستضاف عبر Vercel وTurso. بنستخدمهم لمراجعة المشروع والرد عليك. بلاش تبعت بيانات شخصية حساسة أو كلمات مرور.','提交后，您填写的内容、授权信息和请求标识符将发送至由 Vercel 和 Turso 托管的内部项目系统，供我们评估需求并回复。请勿填写敏感个人信息或密码。'),
 L('This site is hosted on GitHub Pages. Hosting providers may process network and log data to deliver and protect the service. Vimeo’s embedded player loads when you press play. External services follow their own privacy policies.','الموقع مستضاف على GitHub Pages. مقدمو الاستضافة ممكن يعالجوا بيانات الاتصال والسجلات لتشغيل الخدمة وحمايتها. مشغّل Vimeo بيتحمّل لما تدوس تشغيل. كل خدمة خارجية ليها سياسة خصوصية خاصة بيها.','本站托管在 GitHub Pages。托管服务商可能为提供和保护服务而处理网络和日志信息。点击播放才会加载 Vimeo 播放器。第三方服务适用各自的隐私政策。'),
 L('Choosing email or WhatsApp opens a draft in that service. Check the text before sending. For questions, corrections or deletion requests, contact','لو اخترت الإيميل أو واتساب هتفتح مسودة في الخدمة اللي اخترتها. راجع النص قبل الإرسال. للاستفسار أو تعديل بياناتك أو طلب حذفها، اكتب لنا على','选择邮件或 WhatsApp 会在相应服务中打开草稿。请在发送前核对。咨询、更正或申请删除信息，请联系')+' <a class="line" dir="ltr" href="mailto:pola@rasmy.co">pola@rasmy.co</a>.']
 page('privacy',title,desc,intro('RASMY',title,desc)+'<article class="reading">'+''.join('<p>'+p+'</p>' for p in paras)+'</article>')
 title=L('Page not found','الصفحة مش موجودة','找不到页面')
 page('404',title,title,intro('404',title,link('index',L('Back to the studio','العودة للرئيسية','返回首页'))))
 urls.pop()
def build():
 global NAV,urls,arabic,chinese,locale
 urls=[]
 for locale in ('en','ar','zh'):
  arabic=locale=='ar'
  chinese=locale=='zh'
  NAV=[('works',L('Films','الأفلام','作品')),('services',L('Services','الخدمات','服务')),('about',L('Studio','الاستوديو','工作室')),('rates',L('Rates','الأسعار','报价'))]
  services()
  home()
  archive()
  for i in range(len(posters)):film(i)
  founder()
  rates()
  contact()
 (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+u+'</loc></url>\n' for u in urls)+'</urlset>\n')
 print(len(urls),'public pages + 3 error pages')
if __name__=='__main__':build()
