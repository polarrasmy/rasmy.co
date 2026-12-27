# coding: utf-8
"""Build the static trilingual site. Python 3.10+ standard library."""
from pathlib import Path
from html import escape as e
import json, re
import sys, group, king, units
import cinema, motion, making
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'tools'/'pages'
ROOT=ROOT/'dist' if (ROOT/'dist'/'RASMY.svg').exists() else ROOT
BASE='https://rasmy.co'
CREDIT='Pola Raafat Rasmy Gindy'
APPLE='https://tv.apple.com/us/movie/fountain-of-youth/umc.cmc.z5xrwbjg3gergiowhrzg61tq'
posters=[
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
def languages(name):return motion.language(name,locale,route,L)
def nav(name):
 links=''.join(f'<a href="{route(k)}"'+(' aria-current="page"' if k==name else '')+'>'+v+'</a>' for k,v in NAV)
 return f'''<a class="skip" href="#main">{L('Skip to content','تخطَّ إلى المحتوى')}</a>
 <header class="head"><a class="brand" href="{route('index')}" aria-label="{L('RASMY home','رسمي الرئيسية')}">{mark()}<span class="gr-micro" dir="ltr">GROUP</span></a>
 <nav id="nav" aria-label="{L('Main navigation','القائمة الرئيسية')}">{links}<a class="navbrief" href="{route('plan')}">{L('Start a project','ابدأ مشروعك')} ↗</a></nav>
 <div class="navend">{motion.toggle(L) if name!='index' else ''}{languages(name)}
 {link('plan',L('Start a project','ابدأ مشروعك'),'ncta')}<button type="button" id="menu" aria-controls="nav" aria-expanded="false">{L('Menu','القائمة')} <i></i></button></div></header>'''
def foot(name):
 links=''.join(f'<a href="{route(k)}">{v}</a>' for k,v in NAV+[('collections',L('Collections','المجموعات','影单')),('unit-products',L('Products','المنتجات','产品')),('services',L('Production','الإنتاج','制片')),('automotive',L('Vehicles','العربيات','车辆')),('agencies',L('Agencies','الوكالات','代理商')),('pricing',L('Pricing','التسعير','报价')),('guides',L('Guides','أدلة','指南')),('plan',L('Plan a project','خطّط لمشروعك','项目规划')),('contact',L('Project brief','طلب مشروع')),('privacy',L('Privacy','الخصوصية'))])
 return f'''<footer id="contact"><div class="frow"><div>{tag(L('NEW PROJECTS','مشروعات جديدة'))}<h2><a href="{route('contact')}">{L('Talk to Pola','اتكلم مع بولا')} <span class="arrow">↗</span></a></h2></div>
 <div class="channels"><a dir="ltr" href="mailto:pola@rasmy.co">pola@rasmy.co</a></div></div>
 <div class="fnav">{links}</div><div class="bottom"><a href="{route('index')}">{mark()}</a><span>© 2026 RASMY</span><a href="https://vimeo.com/polarasmy">Vimeo ↗</a><a href="https://www.instagram.com/polarasmy/">Instagram ↗</a><a href="https://www.behance.net/PolaRasmy">Behance ↗</a><a href="https://www.linkedin.com/in/polarasmy">LinkedIn ↗</a></div></footer>'''
def page(name,title,desc,body,og='section1-image.webp',dark=False,extra=''):
 lang=L('en','ar','zh-Hans'); url=BASE+route(name)
 meta={'@context':'https://schema.org','@type':'Organization','name':'RASMY Group','alternateName':['رسمي','RASMY'],'url':BASE+'/','email':'pola@rasmy.co','sameAs':['https://vimeo.com/polarasmy','https://www.instagram.com/polarasmy/'],'founder':{'@type':'Person','name':'Pola Rasmy','alternateName':CREDIT,'jobTitle':'Founder and Director'}}
 cover=og if og.startswith('https://i.vimeocdn.com/') else BASE+'/'+og.lstrip('/')
 robots='noindex,follow' if name=='404' else 'index,follow,max-image-preview:large'
 doc=f'''<!doctype html>
<html lang="{lang}" dir="{L('ltr','rtl','ltr')}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} — {L('RASMY','رسمي','RASMY')}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{BASE+route(name,"en")}"><link rel="alternate" hreflang="ar" href="{BASE+route(name,"ar")}"><link rel="alternate" hreflang="zh-Hans" href="{BASE+route(name,"zh")}"><link rel="alternate" hreflang="x-default" href="{BASE+route(name,"en")}">
<meta name="theme-color" content="#10100f"><meta property="og:type" content="website"><meta property="og:site_name" content="RASMY"><meta property="og:title" content="{e(title)} — RASMY"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{e(cover)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/signature.svg" type="image/svg+xml"><link rel="preload" as="font" href="/fonts/inter-latin.woff2" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/studio.css?v=4"><script defer src="/studio.js?v=4"></script>{extra}
<meta name="robots" content="{robots}"><link rel="preconnect" href="https://player.vimeo.com"><link rel="stylesheet" href="/motion.css?v=1"><script defer src="/motion.js?v=1"></script>
<link rel="stylesheet" href="/group.css"><script defer src="/group.js"></script>
<script type="application/ld+json">{json.dumps(meta,ensure_ascii=False)}</script>
</head><body class="{'overlay' if dark else 'inside'} {name}">{nav(name)}<main id="main" tabindex="-1">{body}</main>{foot(name)}</body></html>'''
 for symbol,cls in [('↗','out'),('→','right'),('←','left'),('↓','down')]:
  doc=doc.replace(symbol,'<span class="icon '+cls+'" aria-hidden="true"></span>')
 doc=re.sub(r'((?:href|src)="/[a-z-]+\.(?:css|js))(?:\?v=[^"]*)?"',r'\1?v=rg27a"',doc)
 doc=doc.replace('/cinema.js?v=rg27a','/cinema.js?v=rg26b')
 if name in ('index','projects'):
  doc=doc.replace('/group.css?v=rg27a','/group.css?v=light1').replace('/group.js?v=rg27a','/group.js?v=light1')
 dest=ROOT/(locale if locale!='en' else '')/(name+'.html')
 dest.parent.mkdir(exist_ok=True);dest.write_text(doc);urls.append(url)
def category(n):
 return [L('Automotive','سيارات'),L('Architecture','عمارة وعقارات'),L('Culture & brands','ثقافة وعلامات تجارية'),L('Destinations','وجهات')][n]
def card(i):
 slug,id,poster,cat,port=posters[i]; d=films[id]
 return f'''<a class="tile" data-cat="{cat}" href="{route(slug)}"><div class="tilepic" data-motion="{id}">{img(poster,d['frame_'+locale])}<span class="corner">{L('View film','شاهد الفيلم')} ↗</span></div>
 <div class="tilecap"><h3 dir="auto">{e(d['title'])}</h3><span>{category(cat)}</span></div></a>'''
def grid(ids):return ''.join(card(i) for i in ids)
def sectiontitle(title,linkto=None):return f'<div class="sectiontitle"><h2>{title}</h2>{link(*linkto) if linkto else ""}</div>'
def credit():
 return f'''<article class="credit">{img('fountainofyouth.webp','Fountain of Youth')}<div class="creditcopy">{tag(L("Founder credit  /  Apple TV+","من أعمال المؤسس  /  Apple TV+"))}<h2 dir="ltr">Fountain<br><em>of Youth</em></h2><p><bdi>{CREDIT}</bdi><br><bdi>Camera Crew</bdi> · 2025</p>{link('fountain-of-youth',L('Film credit','تفاصيل المشاركة'))}</div></article>'''
def intro(k,title,para):
 return f'<div class="intro"><div>{tag(k)}<h1>{title}</h1></div><p>{para}</p></div>'
def service_rows():
 return '<div class="servrows">'+''.join(f'<a href="{route(s[0])}"><small></small><strong>{s[1]}</strong><span>{s[2]}</span><b class="arrow">↗</b></a>' for i,s in enumerate(SERV))+'</div>'
def archive():
 title=L('Film library','مكتبة الأفلام','作品库')
 desc=L('Films from Pola Rasmy’s archive. Browse by subject, search and play a film.', 'أرشيف بولا رسمي. اختار التصنيف، دوّر على فيلم وشغّله هنا.', '浏览 Pola Rasmy 的影片，按类别筛选、搜索和播放。')
 page('works',title,desc,cinema.render(locale,posters,route,False),'shkoon.webp',extra=cinema.EXTRA)
def film(i):
 slug,id,poster,cat,port=posters[i];d=films[id];title=e(d['title']);direc=L('Vertical','رأسي','竖版') if port else L('Landscape','أفقي','横版')
 desc=d[locale]
 if slug in ('morshedy','jolion','haval-h6'):desc+=' '+group.credit(L)
 kind=['auto','place','film','place'][cat]
 more=[j for j,r in enumerate(posters) if j!=i and r[3]==cat]+[(i+1)%len(posters),(i+2)%len(posters)]
 body=f'''<div class="filmhead"><a href="{route('works')}">{L('← All films','كل الأفلام →')}</a><span>{category(cat)} &nbsp; / &nbsp; {direc}</span></div>
 <div class="ftitle"><h1 dir="auto">{title}</h1><a class="line" href="https://vimeo.com/{id}" target="_blank" rel="noopener">{L('Watch on Vimeo','شاهد على Vimeo')} ↗</a></div>
 <div class="stage {'portrait' if port else ''}"><button class="play" type="button" data-vimeo="{id}" aria-label="{L('Play','شغّل')} {title}">{img(poster,d['frame_'+locale],'',True)}<span class="playcircle"><i></i></span></button></div>
 <div class="playhint"><span>{L('Play the full film with sound.','شغّل الفيلم كامل بالصوت.','播放有声完整版。')}</span><a href="https://vimeo.com/{id}" target="_blank" rel="noopener">{L('Open directly on Vimeo','افتح الفيديو مباشرة على Vimeo')} ↗</a></div>
 <section class="manifest filmnote"><div>{tag(L("FRAME NOTES","عن الكادر"))}<p>{e(desc)}</p></div><div>{tag(L("POLA RASMY  /  ARCHIVE","أرشيف بولا رسمي"))}<p>{L('Planning a similar shoot? Include this title as a reference when you send your brief.','بتحضّر لتصوير شبيه؟ ضيف اسم الفيلم كمرجع في طلبك.')}</p>{link('contact',L('Use this reference','اختار الفيلم كمرجع','以此为参考'),'solid','?type='+kind+'&amp;ref='+slug)}</div></section>
 <section class="wrap more">{sectiontitle(L('More films','أفلام تانية'),('works',L('Film archive','الأرشيف')))}<div class="tiles">{grid(list(dict.fromkeys(more))[:2])}</div></section>'''
 page(slug,title+' · '+category(cat),desc,body,poster)
def services():
 global SERV
 SERV=[
 ('commercials',L('Product & automotive','المنتجات والسيارات','产品与汽车'),L('Launch films and cutdowns','أفلام إطلاق ونسخ قصيرة','新品发布片与短版剪辑'),'auto','haval-card.webp',
 L('Start with one product detail. Plan how light, movement and the final reveal will make it visible on a phone as well as a large screen.','نبدأ بتفصيلة واحدة في المنتج. نختار الإضاءة والحركة وتوقيت ظهوره عشان التفصيلة تفضل واضحة على الموبايل والشاشة الكبيرة.','从一个产品细节开始，安排光线、运动和揭晓时机，让它在手机和大屏上都清晰可见。'),
 L('Send the model or product, approved claims, launch date, available locations and any restrictions on road or studio use.','ابعت الموديل أو المنتج، والمواصفات المعتمدة، وموعد الإطلاق، والأماكن المتاحة، وأي قيود على التصوير.','请提供车型或产品、已获批准的卖点、上市日期、可用场地及道路或影棚拍摄限制。'),[0,5]),
 ('destinations',L('Places & hospitality','الوجهات والضيافة','目的地与酒店'),L('Hotels, architecture and travel','فنادق وعمارة وسفر','酒店、建筑与旅行'),'place','gold.jpg',
 L('A place can be introduced through a guest’s first walk, the light in a room or the change from day to night. We build the shoot around access and operating hours.','ممكن نحكي عن المكان من أول مشوار للضيف، أو النور جوه الأوضة، أو لحظة انتقال النهار لليل. بنرتب التصوير على حسب جاهزية الموقع ومواعيد التشغيل.','可以从客人的第一段路、房间里的光线或昼夜交替讲起。拍摄计划会配合现场开放时间和运营安排。'),
 L('Share the spaces cleared for filming, opening window, access times, guest privacy rules and the booking action you want viewers to take.','حدد المساحات الجاهزة، وموعد الافتتاح المتوقع، وساعات الدخول، وقواعد خصوصية الضيوف، وخطوة الحجز المطلوبة.','请提供可拍摄空间、预计开业时间、进场时段、住客隐私要求和预订目标。'),[6,9]),
 ('social',L('Social content','محتوى المنصات','社交媒体内容'),L('Scripts, shoots and vertical edits','كتابة وتصوير ومونتاج رأسي','脚本、拍摄与竖屏剪辑'),'social','cherry-card.webp',
 L('Plan six short films around one shoot day. Each starts with one audience question and ends with a specific action, from saving an idea to booking a visit.','بنخطط لستة فيديوهات من يوم تصوير واحد. كل فيديو بيبدأ بسؤال عند الجمهور وبينتهي بخطوة واضحة، زي حفظ الفكرة أو حجز زيارة.','围绕一天拍摄策划六条短片。每条从受众关心的一个问题切入，引导观众收藏内容或预约到访。'),
 L('Send the channels, audience, posting dates and offers. The production plan covers scripts and edits. Publishing, moderation and paid media need separate scopes.','ابعت المنصات والجمهور ومواعيد النشر والعروض. خطة الإنتاج تشمل النصوص والمونتاج. النشر والردود والإعلانات الممولة لكل منها اتفاق منفصل.','请提供平台、受众、发布日期和活动信息。制作方案包括脚本及剪辑。账号发布、互动管理与广告投放另行约定。'),[4,8]),
 ('production',L('Egypt & China','الإنتاج في مصر والصين','埃及与中国制片'),L('Local production support','تنسيق الإنتاج المحلي','本地制片支持'),'services','cairo.webp',
 L('We coordinate location options, local crew, equipment, translation and logistics. The quote separates coordination fees from supplier costs.','بننسّق المواقع وفريق التصوير والمعدات والترجمة والتنقلات. عرض السعر بيفصل أتعاب التنسيق عن تكلفة الموردين.','我们协调场地、当地团队、设备、翻译及交通，并在报价中分列制片服务费和供应商成本。'),
 L('Share the city, shoot dates, crew size, equipment list and intended usage. Access, permits and crew availability are confirmed before booking.','ابعت المدينة وتواريخ التصوير وحجم الفريق والمعدات والاستخدام. بنأكد الدخول والتصاريح وتوافر الفريق قبل الحجز.','请提供城市、拍摄日期、团队规模、设备清单及用途。预订前需确认场地准入、许可和人员档期。'),[2,6]),
 ('lab',L('Creative AI lab','معمل التجارب البصرية','AI 创意实验室'),L('Storyboards and concept films','لوحات مشاهد وأفلام تصوّرية','分镜与概念短片'),'ailab','rasmy-lab-ai-film-001.webp',
 L('Cairo × Shanghai 2050 is an independent AI concept study. A short concept film or a storyboard can help you test visual direction before a location shoot.','القاهرة × شنغهاي ٢٠٥٠ تجربة مستقلة بالذكاء الاصطناعي. ممكن نختبر اتجاه الصورة بفيلم تصوّري قصير أو لوحات مشاهد قبل التصوير.','「开罗 × 上海 2050」是独立的 AI 概念研究。通过概念短片或分镜，可以在实拍前测试视觉方向。'),
 L('Describe the world, reference material you control and any limits on AI. We agree on permitted inputs, disclosure and intended use before development.','اشرح العالم البصري المطلوب والمراجع المسموح باستخدامها وقيود الذكاء الاصطناعي. بنتفق على المواد والإفصاح والاستخدام قبل التنفيذ.','请说明希望呈现的世界、已获授权的参考资料以及 AI 使用限制。制作前先确认可用素材、披露方式及使用范围。'),[])]
 title=L('Services','الخدمات','服务')
 desc=L('Choose a project type, see what to prepare and request a production estimate.','اختار نوع مشروعك، وشوف المطلوب لتجهيز تقدير تكلفة الإنتاج.','选择项目类型，了解准备事项并申请制作估价。')
 body=intro('RASMY',title,desc)+'<div class="servicegrid">'+''.join(f'<a href="{route(key)}"><div class="service-art" data-motion="{posters[picks[0]][1] if picks else ""}">{img(photo)}</div><small>{sub}</small><h2>{label} ↗</h2></a>' for i,(key,label,sub,t,photo,blurb,ask,picks) in enumerate(SERV))+'</div>'
 page('services',title,desc,body)
 for key,label,sub,t,photo,blurb,ask,ids in SERV:
  body=f'''<section class="cover"><div class="cover-art" data-motion="{posters[ids[0]][1] if ids else ''}">{img(photo,label,'',True)}</div><div>{tag(sub)}<h1>{label}</h1></div></section>
  <section class="wrap detail"><div><h2>{label}</h2><p>{blurb}</p></div><div><h3>{L('What to send','محتاجين إيه منك؟','需要提供的资料')}</h3><p>{ask}</p>{brief(t)} {link('plan',L('Combine services','اختار أكتر من خدمة','组合服务'))}</div></section>'''
  if key=='production':body+=f'<div class="cities"><figure>{img("cairo.webp","Cairo")}<figcaption>{L("Cairo","القاهرة","开罗")}</figcaption></figure><figure>{img("shangai.webp","Shanghai")}<figcaption>{L("Shanghai","شنغهاي","上海")}</figcaption></figure></div>'
  if ids:body+='<section class="wrap more">'+sectiontitle(L('From the archive','من الأرشيف','作品选辑'),('works',L('All films','كل الأفلام','全部作品')))+'<div class="tiles">'+grid(ids)+'</div></section>'
  else:body+='<section class="wrap more">'+sectiontitle('Cairo × Shanghai 2050',('services',title))+'</section>'
  page(key,label,blurb,body,photo,True)
def founder():
 title=L('About RASMY','عن رسمي','关于 RASMY')
 a=L('Pola Rasmy is a cinematographer and editor. At RASMY he brings together the people a project needs. For King Long Egypt that meant building the website, planning the posts and managing the social channels together.','بولا رسمي مصوّر ومونتير، وبيجمع لكل مشروع الناس اللي محتاجها. في كينج لونج مصر مثلًا، فريق رسمي صمّم وبرمج الموقع، وبيخطّط للمحتوى ويدير صفحات السوشيال.','Pola Rasmy 是摄影师和剪辑师，也是 RASMY 的创始人。他根据项目组建团队。例如在金龙埃及项目中，团队负责网站设计与开发、内容策划和社交账号运营。')
 steps=[(L('The brief','الموجز','需求沟通'),L('Define the audience, message, channels and budget.','نحدد الجمهور والرسالة والمنصات والميزانية.','明确受众、信息、渠道及预算。')),(L('Treatment','المعالجة','创意方案'),L('Agree on the visual approach, deliverables and usage rights.','نتفق على اتجاه الصورة والتسليمات وحقوق الاستخدام.','确认视觉方向、交付内容与使用权。')),(L('Production','التصوير','拍摄'),L('Confirm crew, locations and schedule before the shoot.','نراجع الفريق والمواقع والجدول قبل التصوير.','开拍前确认团队、场地与日程。')),(L('Post','المونتاج','后期'),L('Review the edit, grade, sound and versions before delivery.','نراجع المونتاج والألوان والصوت والمقاسات قبل التسليم.','交付前审核剪辑、调色、声音与各版本。'))]
 body=f'''{intro('RASMY GROUP',title,a)}
 <section class="profile">{img("about.webp","Pola Rasmy","",True)}<div>{tag(L("Founder & director","المؤسس والمخرج","创始人兼导演"))}<h2 dir="ltr">Pola Rasmy</h2><p>{L("Working between Egypt and China, Pola is your contact for a shoot, a website or both. The film archive also includes his camera and editing assignments for other production companies.","بولا هو اللي هتتكلم معاه في مشروعك، سواء محتاج تصوير في مصر أو الصين، أو موقع يكمّل الحملة. أرشيف الأفلام بيضم كمان شغله في التصوير والمونتاج لحساب شركات إنتاج تانية.","无论是在埃及或中国拍摄，还是为宣传活动制作网站，都由 Pola 直接对接。影片库也收录了他受其他制作公司委托拍摄、剪辑的作品。")}</p>{brief()}</div></section>
 <section class="wrap paper steps">{sectiontitle(L('How a film takes shape','بنعمل الفيلم إزاي؟','影片制作过程'))}'''+''.join(f'<div><small></small><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(steps))+'</section>'+credit()
 page('about',title,a,body,'about.webp')
 desc=CREDIT+' · Camera Crew · Fountain of Youth · Apple TV+'
 c=f'''<section class="cover feature">{img("fountainofyouth.webp","Fountain of Youth","",True)}<div>{tag(L('Founder credit','مشاركة المؤسس','创始人个人作品履历')+' / Apple TV+')}<h1 dir="ltr">Fountain of Youth</h1></div></section>
 <section class="wrap detail"><div>{tag(L('Camera department','فريق الكاميرا','摄影组'))}<h2 dir="ltr">{CREDIT}</h2><p dir="ltr">Camera Crew</p></div><div><h3>{L('Directed by Guy Ritchie','إخراج جاي ريتشي','导演 盖·里奇')}</h3><p>Apple Original Films · 2025</p><a class="solid" href="{APPLE}" target="_blank" rel="noopener">{L('Watch on Apple TV','شاهد على Apple TV','在 Apple TV 观看')} ↗</a>{link('about',title)}</div></section>'''
 page('fountain-of-youth','Fountain of Youth · '+CREDIT,desc,c,'fountainofyouth.webp',True)
def contact():
 title=L('Start a project','ابدأ مشروعك','发起项目')
 desc=L('Pick the services you need and tell us what you want to achieve. One person at RASMY coordinates your project.','اختار الخدمات اللي محتاجها واحكيلنا عايز توصل لإيه. مسؤول واحد من رسمي هينسّق معاك المشروع.','选择所需服务并告诉我们您的目标。RASMY 由一名项目负责人全程对接。')
 form=(DATA/('brief'+('' if locale=='en' else '-'+locale)+'.html')).read_text()
 body=intro('RASMY  /  '+L('Enquiries','استفسارات','咨询'),title,desc)+'<section class="contactgrid"><aside><h2 dir="ltr">Pola Rasmy</h2><p><a dir="ltr" href="mailto:pola@rasmy.co">pola@rasmy.co</a></p>'+link('privacy',L('How we use your details','استخدام البيانات','隐私说明'))+'</aside>'+form+'</section>'
 page('contact',title,desc,body,extra='<link rel="stylesheet" href="/brief-extra.css"><script defer src="/brief.js?v=5"></script>')
 title=L('Privacy','الخصوصية','隐私说明')
 desc=L('How RASMY handles your project brief.','إزاي رسمي بتتعامل مع بيانات مشروعك.','RASMY 如何处理项目需求信息。')
 paras=[
 L('Your brief stays on this page until you choose to copy it or open a draft in another service. Leave out sensitive personal information and passwords.','طلبك بيفضل في الصفحة لحد ما تنسخه أو تفتح مسودة في خدمة تانية. بلاش تكتب بيانات حساسة أو كلمات مرور.','需求信息只保留在此页面，直到您选择复制或在其他服务中打开草稿。请勿填写敏感信息或密码。'),
 L('Hosting and video providers process connection data. Visible film previews can play automatically without sound through Vimeo. Use the pause button to stop them. This preference is saved on your device. Your project details are sent only when you send the email yourself.','خدمات الاستضافة والفيديو بتعالج بيانات الاتصال. معاينات الأفلام الظاهرة ممكن تشتغل تلقائي من Vimeo من غير صوت. تقدر توقفها من زر الإيقاف واختيارك بيتحفظ على الجهاز. تفاصيل طلبك بتوصلنا لما تبعت الإيميل بنفسك.','托管和视频服务商会处理网络连接数据。屏幕内的 Vimeo 预览可静音自动播放。暂停选择会保存在您的设备上。只有您在邮箱中发送邮件后，我们才会收到您的项目资料。'),
 L('The email button opens a draft in your mail app. Check the text before sending. For questions, corrections or deletion requests, contact','زر البريد بيفتح مسودة في تطبيق الإيميل عندك. راجع النص قبل الإرسال. للاستفسار أو تعديل بياناتك أو طلب حذفها، اكتب لنا على','点击邮件按钮即可在邮件应用内打开草稿。请在发送前核对。咨询、更正或申请删除信息，请联系')+' <a class="line" dir="ltr" href="mailto:pola@rasmy.co">pola@rasmy.co</a>.']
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
  NAV=[('projects',L('Work','المشاريع','案例')),('group',L('Teams','الفرق','团队')),('works',L('Films','الأفلام','影片')),('breakdowns',L('How it’s made','إزاي اتعملت','制作解析')),('about',L('About','عن رسمي','关于我们'))]
  services()
  group.render(sys.modules[__name__])
  units.render(sys.modules[__name__])
  king.render(sys.modules[__name__])
  making.render(sys.modules[__name__])
  archive()
  motion.collections(locale,posters,route,L,page)
  motion.newfilms(locale,posters,route,L,page,brief)
  for i in range(len(posters)):film(i)
  founder()
  contact()
  for old,new in [('rates','plan'),('fendi','works')]:
   href=route(new)
   label=L('Continue to RASMY','كمّل على موقع رسمي','前往 RASMY')
   redirect=f'<!doctype html><html lang="{L("en","ar","zh-Hans")}" dir="{L("ltr","rtl","ltr")}"><head><meta charset="utf-8"><meta name="robots" content="noindex,follow"><link rel="canonical" href="{BASE+href}"><meta http-equiv="refresh" content="0;url={href}"><title>{label}</title></head><body><a href="{href}">{label}</a></body></html>'
   (ROOT/route(old).lstrip('/')).write_text(redirect)
 (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+u+'</loc></url>\n' for u in urls)+'</urlset>\n')
 print(len(urls),'public pages + 3 error pages')
if __name__=='__main__':build()
