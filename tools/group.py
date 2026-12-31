"""RASMY Group."""
import motion
from html import escape as e

def credit(L):
 return L('Pola Rasmy filmed and edited this piece on assignment for another company.','بولا رسمي صوّر الفيلم وعمل المونتاج بتكليف من شركة تانية.','Pola Rasmy 受另一家公司委托，负责本片的拍摄与剪辑。')

def render(b):
 L,R,A,I=b.L,b.route,b.link,b.img
 def video(name,poster):
  return f'<video muted playsinline preload="none" loop class="gr-loop" aria-hidden="true" poster="/{poster}" data-file="/{name}.mp4"></video>'
 def title(num,name,large=False):
  h='h1' if large else 'h2'
  return f'<div class="g-title"><small dir="ltr">{num}</small><{h}>{name}</{h}></div>'
 def go(name,label):return f'<a class="g-go" href="{R(name)}">{label}<span>↗</span></a>'
 def mast(id,name,copy):
  return f'<header class="g-mast"><small dir="ltr">RASMY GROUP &nbsp; / &nbsp; {id}</small><h1>{name}</h1><p>{copy}</p></header>'
 def watch(slug,label):
  return f'<a class="g-play" href="{R(slug)}"><i></i>{label}</a>'
 purpose=L('Launching a product and need a film, a site and a month of posts? Send one brief. Pola will bring the right people together.','بتنزّل منتج وعايز إعلان وموقع وشهر محتوى؟ ابعت التفاصيل مرة واحدة، وبولا هينسّق معاك شغل الفرق.','发布新品需要影片、网站和一个月的社交内容？提交一次需求，由 Pola 协调各个团队。')
 teams=[
 ('films','Films',L('I need a commercial','عايز إعلان','拍一支广告'),L('Concept, direction, production and editing','فكرة وإخراج وتصوير ومونتاج','创意、导演、制作与剪辑'),'guest.jpg'),
 ('studio','Studio',L('I need a content calendar','عايز إدارة سوشيال وكالندر','策划社交内容'),L('Brand identity, design and social management','هوية وتصميم ومحتوى وإدارة حسابات','品牌设计、内容日历与账号运营'),'cherry-card.webp'),
 ('digital','Digital',L('I need a website or app','عايز موقع أو تطبيق','开发网站或应用'),L('Research, interface design, development and launch','تجربة المستخدم والتصميم والبرمجة والنشر','用户研究、界面设计、开发与上线'),'king-site.jpg'),
 ('labs','Labs',L('I need a shot we can’t film','عايز أنفّذ مشهد صعب تصويره','制作难以实拍的镜头'),L('AI, 3D, CGI and previsualisation','ذكاء اصطناعي وثري دي ومؤثرات بصرية','AI、三维、CGI 与预演'),'rasmy-lab-ai-film-001.webp'),
 ('products','Products',L('I need software for my team','عايز نظام يدير شغل فريقي','为团队搭建业务系统'),L('SaaS and operations tools · Kenisty & VELTRA','برامج تشغيل وإدارة · كنيستي وVELTRA','订阅软件与运营工具 · Kenisty 和 VELTRA'),'about.webp')]
 need=L('What do you need?','محتاج إيه؟','您需要什么？')
 tcopy=L('Five specialist teams. One point of contact.','خمس فرق متخصصة. وتواصلك مع شخص واحد.','五个专业团队，一个对接人。')
 plan=L('Combine services','اختار أكتر من خدمة','组合服务')
 def directory(full=False):
  links=''.join(f'''<a href="{R("unit-"+s)}" class="g-team"><small dir="ltr">0{i}</small><b>{a}</b><span>{d}</span><strong dir="ltr">RASMY {n}</strong><i>↗</i></a>''' for i,(s,n,a,d,p) in enumerate(teams,1))
  return f'''<section class="g-part g-teams" id="teams">{"" if full else title("01",need)}<div class="g-directory">{links}</div><div class="g-below"><p>{tcopy if not full else L('Already have a brief? Choose the teams you need.','عارف محتاج إيه؟ جمّع الفرق اللي هتشتغل معاك.','已有明确需求？选择适合您的团队。')}</p>{go("plan",plan)}</div></section>'''
 cases=[
 ('king-long',L('King Long Egypt','كينج لونج مصر','金龙汽车埃及'),L('Does 15 include the driver?','الـ١٥ دول بالسواق؟','15 座，算司机吗？'),L('Website • Content calendar • Social','الموقع • خطة المحتوى • السوشيال','网站 · 内容日历 · 社交运营'),'king','king-site.jpg'),
 ('haval','HAVAL Jolion Pro',L('Seventeen seconds in a vertical frame','١٧ ثانية في كادر رأسي','十七秒的竖屏镜头'),L('Camera & edit • Studio','تصوير ومونتاج • استوديو','摄影与剪辑 · 棚拍'),'haval','blue.jpg'),
 ('morshedy',L('Morshedy Group','مجموعة المرشدي','Morshedy Group'),L('From above the stage into the crowd','من فوق المسرح لوسط الجمهور','从舞台上空到观众席'),L('Camera & edit • Live event','تصوير ومونتاج • حفل حي','摄影与剪辑 · 活动现场'),'morshedy','guest.jpg')]
 def casegrid(full=False):
  site=f'<div class="g-showroom">{I("king-site.jpg",cases[0][1])}{I("king-compare.jpg")}</div>'
  cards=''.join(f'''<a class="g-case g-lift" href="{R('case-'+s)}"><figure>{site if v=="king" else video(v,p)}<span class="g-circ" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="{L('M5 19 19 5M6 5h13v13','M19 19 5 5M18 5H5v13','M5 19 19 5M6 5h13v13')}"/></svg></span></figure><small>{lab}</small><h3><bdi>{nm}</bdi></h3><p>{line}</p></a>''' for s,nm,line,lab,v,p in cases)
  return f'''<section class="g-part g-work" id="work">{"" if full else title("02",L("Selected projects","مشاريع مختارة","精选案例"))}<div class="g-casegrid">{cards}</div></section>'''
 def match():
  return f'''<section class="g-match g-part"><div class="g-matchcopy">{title("04",L("Follow the light","امشي ورا النور","跟着光走"))}
  <p>{L('We cut from a headlamp to a stage light. Drag the line to compare the frames, then play the cut at full speed.','قصّينا من فانوس العربية لكشّاف المسرح والنور في نفس مكانه. حرّك الفاصل عشان تقارن الكادرين، وبعدها شوف النقلة بسرعتها.','摄影棚里的车灯与人群上方的聚光灯。拖动分界线对比画面，再播放剪辑片段。')}</p>
  <button class="g-play playcut" type="button"><i></i><span>{L("Play the cut","شغّل النقلة","播放转场")}</span> <small dir="ltr">00:03</small></button>
  <div class="g-links">{A('case-haval',cases[1][1])}{A('case-morshedy',cases[2][1])}</div></div>
  <figure class="g-compare" dir="ltr">{I('beam.jpg','HAVAL Jolion Pro')}{I('rig.jpg','Morshedy Group','g-first')}<i><b>‹ &nbsp; ›</b></i><input aria-label="{L("Compare the two shots","قارن بين اللقطتين","对比两个镜头")}" type="range" min="0" max="100" value="50"><figcaption><span>MORSHEDY</span><span>HAVAL</span></figcaption><video muted playsinline preload="none" aria-hidden="true" data-file="/match.mp4"></video></figure></section>'''

 def proof():
  stats=[('2018',L('the year Pola started filming','السنة اللي بولا بدأ يصوّر فيها','Pola 开始拍摄的年份')),
   ('49',L('films in the archive','فيلم في الأرشيف','部影片收录在影片库')),
   ('3',L('languages on every page: Arabic, English, Chinese','لغات في كل صفحة: عربي وإنجليزي وصيني','种语言：阿拉伯语、英语、中文')),
   ('2',L('production bases: Cairo and Shanghai','قاعدتين للتصوير: القاهرة وشنغهاي','个制作基地：开罗与上海'))]
  cells=''.join(f'<div class="g-stat"><b dir="ltr">{n}</b><span>{t}</span></div>' for n,t in stats)
  names=['King Long Egypt','HAVAL','SODIC','DAR Global','Morshedy Group','Shkoon']
  row=''.join(f'<li dir="ltr">{e(n)}</li>' for n in names)
  apple=f'<a class="g-apple" href="{R("fountain-of-youth")}">{L("Camera department, Egypt unit · Fountain of Youth · Apple TV+","قسم الكاميرا، وحدة مصر · <bdi>Fountain of Youth · Apple TV+</bdi>","摄影组，埃及单元 · Fountain of Youth · Apple TV+")} ↗</a>'
  note=L('King Long Egypt is a direct client. Some films were made on assignment for production companies.','كينج لونج مصر عميل مباشر. بعض الأفلام اتعملت بتكليف من شركات إنتاج.','金龙汽车埃及为直接客户。部分影片受制作公司委托完成。')
  return f'''<section class="g-proof" aria-label="{L('RASMY in numbers','رسمي بالأرقام','RASMY 数据')}"><div class="g-stats">{cells}</div>
  <div class="g-brands"><small>{L('Brands in our films','براندات في أفلامنا','影片中的品牌')}</small><ul>{row}</ul>{apple}<p>{note}</p></div></section>'''
 def process():
  steps=[(L('Send one brief','ابعت التفاصيل مرة واحدة','提交一次需求'),L('Pick the services you need on one form. No calls needed to start.','اختار الخدمات اللي محتاجها في فورم واحد. مش لازم مكالمة عشان نبدأ.','在一张表单里选择所需服务，无需先通话。')),
   (L('One estimate','عرض سعر واحد','一份报价'),L('We confirm the details that change the cost, then send one estimate that covers every team.','بنتفق على التفاصيل اللي بتفرق في التكلفة، وبعدين نبعت عرض واحد لكل الفرق.','确认影响成本的细节后，发送一份涵盖所有团队的报价。')),
   (L('Make it','التنفيذ','制作'),L('Filming, design and development run side by side, with Pola as your single contact.','التصوير والتصميم والبرمجة ماشيين مع بعض، وبولا هو الشخص الوحيد اللي بتتواصل معاه.','拍摄、设计与开发同步推进，Pola 是您唯一的对接人。')),
   (L('Hand over','التسليم','交付'),L('You receive the final files, and access to the sites and accounts we set up for you.','بتستلم الملفات النهائية، والدخول على المواقع والحسابات اللي عملناها لك.','交付最终文件，以及我们为您搭建的网站和账号的访问权限。'))]
  li=''.join(f'<li><small dir="ltr">0{i}</small><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(steps,1))
  return f'''<section class="g-part g-process">{title("03",L("How a project runs","المشروع بيمشي إزاي","项目如何推进"))}<ol class="g-steps">{li}</ol><div class="g-below"><p>{purpose}</p>{go("plan",make_label)}</div></section>'''
 archive=L('Film archive','أرشيف الأفلام','影片库')
 def programme():
  siwa=[('867574295',L('Let’s Go to Siwa · 01','يلا نروح سيوة · ٠١','去锡瓦吧 · 01')),('869741265',L('Let’s Go to Siwa · 02','يلا نروح سيوة · ٠٢','去锡瓦吧 · 02'))]
  cards=''.join(f'''<a href="{R(motion.route_name(k,b.posters))}" class="g-set g-lift"><figure data-motion="{k}">{motion.box(k,b.posters)}<span class="g-circ"><i></i></span></figure><div><h3>{label}</h3><small dir="ltr">{motion.time([k])}</small></div></a>''' for k,label in siwa)
  return f'''<section class="g-part g-cinema">{title("05",L('Two films from Siwa','فيلمين من سيوة','锡瓦的两部短片'))}<div class="g-pair">{cards}</div><div class="g-below">{A("collections",L("All four collections","المجموعات الأربعة","四组影单"))}{go("works",archive+' · 49')}</div></section>'''
 def cities():
  return f'''<section class="g-part g-cities">{title("06",L('Egypt and China','مصر والصين','埃及与中国'))}<a href="{R('production')}" class="g-city"><figure>{I('cairo.webp')}<span>{L('Cairo','القاهرة','开罗')}</span></figure><figure>{I('shangai.webp')}<span>{L('Shanghai','شنغهاي','上海')}</span></figure></a><div class="g-below"><p>{L('Location scouting, crews, equipment and translation across two markets.','بننسّق مواقع التصوير والطاقم والمعدات والترجمة في السوقين.','跨市场协调勘景、团队、设备与翻译。')}</p>{go("production",L("Plan a shoot","حضّر للتصوير","筹备拍摄"))}</div></section>'''
 def key():
  return f'''<section class="g-hero">
  <picture class="g-poster" aria-hidden="true"><source media="(max-aspect-ratio: 4/5)" srcset="/opening-tall.jpg?v=light1"><img src="/opening.jpg?v=light1" width="1440" height="810" alt="" fetchpriority="high"></picture>
  <video class="gr-loop" id="reel" aria-hidden="true" playsinline muted loop disablepictureinpicture preload="none" data-file="/connection.mp4?v=light1" data-tall="/portrait.mp4?v=light1"></video>
  <div class="g-shade"></div><div class="g-herotext">
  <h1><img src="/RASMY.svg" alt="RASMY"><span dir="ltr">GROUP</span></h1>
  <p>{L('Films, social, websites and apps.','أفلام وسوشيال ومواقع وتطبيقات.','影片、社交运营、网站与应用。')}</p></div>
  <div class="g-console">
  <a class="g-down" href="#teams">{L('Explore the teams','شوف الفرق','探索团队')} ↓</a>{motion.toggle(L)}</div>
  </section>'''
 make_label=L('Plan a project','خطط لمشروعك','规划项目')
 home=key()+proof()+directory()+casegrid()+process()+match()+programme()+cities()
 b.page('index',L('Group · Films, brands and digital products','مجموعة رسمي للأفلام والهويّات والمنتجات الرقمية','集团 · 影片、品牌与数字产品'),purpose,home,'opening.jpg?v=light1',True)
 b.page('group',L('Our teams','فرق رسمي','团队'),purpose,mast('01',tcopy,purpose)+directory(True)+cities(),'about.webp')
 projects=L('Three projects up close','تلات مشاريع عن قرب','深入三个项目')
 intro=L('A website and social channels for King Long Egypt, alongside two camera and editing assignments from Pola Rasmy’s portfolio.','شغل رسمي الرقمي والسوشيال لكينج لونج مصر، ومعاه مشروعين تصوير ومونتاج من أرشيف بولا رسمي.','RASMY 为金龙埃及制作的网站与社交内容，以及 Pola Rasmy 受托拍摄与剪辑的两部作品。')
 b.page('projects',projects,intro,mast('02',projects,intro)+casegrid(True)+match()+programme(),'guest.jpg')
 for j in (1,2):
  s,nm,line,lab,v,p=cases[j]
  if j==1:
   about=L('How do you introduce a car in seventeen seconds on a phone? Start wide enough to read the silhouette. Move close enough to lose it.','إزاي تعرض عربية في ١٧ ثانية على شاشة موبايل؟ نبدأ بلقطة تبيّن شكل العربية، وبعدين نقرّب لحد ما يفضل النور لوحده.','如何在手机上用十七秒呈现一辆车？先给出完整轮廓，再推近到画面里只剩光。')
   beats=[('blue.jpg','00:00',L('Blue against peach','مساحة للأزرق','留给蓝色的空间'),L('The warm backdrop separates the blue body from the floor. The front corner faces us so both the grille and side are visible.','الخلفية الدافية بتفصل اللون الأزرق عن الأرضية. الزاوية بتورّي الشبكة وجنب العربية في كادر واحد.','暖色背景托出蓝色车身，斜前方视角同时呈现格栅和车侧。')),('red.jpg','00:12',L('Exit in amber','النهاية بلون الكهرمان','以琥珀色收尾'),L('A strip of light fills the frame. Pull back and it becomes the rear lamp, giving us the last angle of the car.','خط نور مالي الشاشة. في اللقطة الأوسع بنكتشف إنه الفانوس الخلفي، ونشوف العربية من ورا.','一条光带占满画面，下一镜揭示尾灯与车尾。'))]
   film='jolion';type_='auto'
  else:
   about=L('At 35 seconds, the stage lights reveal the size of the crowd. Fourteen seconds later, a single smile fills the screen.','عند الثانية ٣٥، إضاءة المسرح بتكشف حجم الحفلة. بعد ١٤ ثانية، الكادر كله بقى ابتسامة واحدة.','第 35 秒，舞台灯光照出人海。14 秒之后，画面里只剩一个笑容。')
   beats=[('gold.jpg','00:04',L('Read the building','شكل المكان','建筑的轮廓'),L('The warm triangles give the eye a path across the wide shot. The next shift is from the scale of the building to the scale of the crowd.','مثلثات النور الدافي بتاخد العين من طرف المبنى للتاني. بعد ما نفهم حجم المكان نقدر نحس بحجم الحضور.','金色三角形引导视线穿过建筑，随后镜头转向人群。')),('opening.jpg','00:35',L('Find the stage','عينك على المسرح','舞台的方向'),L('From above, the blue beams point back to one source. The crowd comes into view as the flare recedes.','من فوق، خطوط النور الأزرق بترجع لنقطة واحدة. لما الوهج بيهدى بيبان الجمهور.','蓝光在空中汇聚，光晕退去，观众逐渐显现。')),('guest.jpg','00:49',L('Stay for the reaction','استنّى رد الفعل','等一个回应'),L('A turn and a smile last less than a second. The camera is now at eye level in the audience.','لفة وابتسامة في أقل من ثانية. الكاميرا بقت في مستوى العين وسط الناس.','不到一秒的回眸和微笑，此时镜头已在观众之中。'))]
   film='morshedy';type_='film'
  cap=L('Watch original film','شوف الفيلم الأصلي','观看原片')
  content=f'''<section class="g-detail"><div class="g-context">{A('projects',L('All projects','كل المشاريع','所有案例'))}<small>{lab}</small></div><h1><bdi>{nm}</bdi></h1>
  <figure class="g-wide">{video(v,p)}{watch(film,cap)}</figure>
  <div class="g-statement"><h2>{line}</h2><div><p>{about}</p><p class="g-by">{credit(L)}</p></div></div>'''
  for pic,tm,t,d in beats:content+=f'<div class="g-beat g-lift"><figure>{I(pic,t)}</figure><div><small dir="ltr">{tm}</small><h3>{t}</h3><p>{d}</p></div></div>'
  nxt=cases[(j+1)%3]
  content+=f'''<div class="g-below">{go(film,cap)}{A("contact",L("Use as reference","اختاره كمرجع","以此为参考"),"line","?type="+type_+"&amp;ref="+v)}</div>
  <div class="g-next"><small>{L("Next project","المشروع الجاي","下一项")}</small>{go('case-'+nxt[0],nxt[1])}</div></section>'''
  b.page('case-'+s,nm,credit(L),content,p)
 options=[('film',L('Ad or film','إعلان أو فيلم','广告或影片'),L('Shoot days, locations, versions and usage rights','أيام التصوير والمواقع والنسخ وحقوق الاستخدام','拍摄天数、场地、版本和使用权')),('social',L('Brand and social','الهوية والسوشيال','品牌与社交'),L('Channels, monthly calendar, design and community management','المنصات والكالندر الشهري والتصميم وإدارة الحسابات','渠道、月度日历、设计与社群运营')),('web',L('Website','موقع إلكتروني','网站'),L('Languages, page types, booking and integrations','اللغات وأنواع الصفحات والحجز والربط بالأنظمة','语言、页面类型、预订与集成')),('product',L('App or business system','تطبيق أو نظام لإدارة الشغل','应用或业务系统'),L('User roles, platforms, workflows and support','صلاحيات المستخدمين والمنصات وخطوات التشغيل والدعم','用户角色、平台、流程与支持')),('labs',L('AI, 3D and CGI','ذكاء اصطناعي و3D وCGI','AI、三维与 CGI'),L('Models, scenes, rendering and post-production','الموديلات وعدد المشاهد والرندر وما بعد الإنتاج','模型、场景、渲染与后期制作'))]
 lead=L('Choose one or more services. We’ll confirm the scope and send one tailored estimate covering the teams you need.','اختار خدمة أو أكتر. هنتفق على التفاصيل اللي بتفرق في التكلفة، ونقدّم لك عرض واحد يجمع شغل كل الفرق.','可选择一项或多项服务。确认范围后，我们会为所选团队提供一份统一报价。')
 choices=''.join(f'<label><input type="checkbox" name="needs" value="{k}"><span><b>{t}</b><span>{d}</span></span></label>' for k,t,d in options)
 make=L('Plan a project','خطط لمشروعك','规划项目')
 body=mast('BRIEF',make,lead)+f'''<form class="g-plan" action="{R('contact')}" method="get">{choices}<div class="g-below"><a class="line" href="{R('contact')}">{L("I need advice","محتاج اقتراح","需要建议")}</a><button class="g-go" type="submit">{L('Continue','كمّل الطلب','继续')} <b dir="ltr" id="qty">0</b> ↗</button></div></form>'''
 b.page('plan',make,lead,body,'about.webp')
