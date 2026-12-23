"""Division pages. Called once per locale by the site build."""
from html import escape


def render(b):
    L, route = b.L, b.route
    group = L('RASMY Group', 'مجموعة رسمي', 'RASMY 集团')

    def textlink(href, title):
        return f'<a class="ru-link" href="{href}">{title}</a>'

    def loop(name, poster):
        return (f'<div class="ru-film"><video class="gr-loop" muted playsinline loop preload="none" '
                f'poster="/{poster}" data-file="/{name}.mp4" aria-hidden="true"></video></div>')

    def index(title, rows):
        lines = ''.join(f'<div class="ru-line"><h3>{label}</h3><p>{copy}</p></div>'
                        for label, copy in rows)
        return f'<section class="ru-index"><h2>{title}</h2><div>{lines}</div></section>'

    # Illustrative team practices, separate from the project credits above them.
    prompts = {
        'films': L('Where do we cut?', 'نقطع فين؟', '在哪里剪？'),
        'studio': L('A post hiding in the comments', 'بوست من سؤال في الكومنتات', '评论里的选题'),
        'digital': L('Did the booking go through?', 'الحجز اتسجّل؟', '预约成功了吗？'),
        'labs': L('Look under the tyres', 'بص تحت العجل', '看看车轮下方'),
        'products': L('Who picks up the next step?', 'مين هيكمّل المتابعة؟', '接下来由谁跟进？'),
    }
    assists = {
        'films': L('In the opening film, the car disappears as the headlight flares. For one frame, your eye stays on that spot. That’s where we put the stage light.',
                   'في افتتاحية رسمي، العربية بتختفي مع وهج الفانوس. عينك لسه في نفس المكان لما نور المسرح يظهر. هنا بالضبط اخترنا نقطع.',
                   '在首页短片中，车身消失在车灯的光晕里。视线还停在原处，舞台灯就在同一位置亮起。这就是剪切点。'),
        'studio': L('“Does that include the driver?” is enough for a week of posts. A reel counts the seats, a carousel compares both vans and a story takes buyers to the comparison page.',
                    '«العدد ده بالسواق؟» سؤال ينفع نطلع منه ريل يعدّ الكراسي، وبوست يقارن العربيتين، وستوري تفتح جدول المقارنة على الموقع.',
                    '“算上司机吗？”一个问题就能做一周内容。短片数座位，轮播图对比车型，限时动态引导进入对比页。'),
        'digital': L('Imagine the connection drops just after you tap Book. If you tap again, do you get two bookings? AI helps suggest test cases. The developer checks the result on a phone.',
                     'تخيّل النت قطع بعد ما دوست «احجز». لو دوست تاني هتلاقي حجزين؟ بنستعين بالذكاء الاصطناعي عشان نقترح مواقف زي دي، والمطوّر بيجرّب النتيجة على الموبايل.',
                     '点击预约后网络断了，再点一次会不会重复预约？AI 辅助设计测试场景，开发者在手机上验证。'),
        'labs': L('A car can look convincing until you look at the ground. On an AI lighting test, we check where the tyre meets the road and whether the reflection on the door agrees with the shadow.',
                  'ممكن العربية تبان مقنعة لحد ما تبص على الأرض. في اختبار الإضاءة بالذكاء الاصطناعي، بنراجع نقطة تلامس العجل مع الطريق واتجاه الضل مع انعكاس النور على الباب.',
                  '车看似真实，地面却可能露出破绽。AI 光照测试中，我们检查车轮与路面的接触点，以及车门反光和阴影的方向。'),
        'products': L('Try a sample visit. Reception marks an arrival. The next person needs to know who is waiting. We test the handoff with made-up records before using a real workflow.',
                      'لما الاستقبال يسجّل وصول حد، مين المفروض يعرف إنه مستني؟ بنجرّب الخطوات ببيانات افتراضية ونراجع إمتى الدور بينتقل من شخص للتاني.',
                      '前台登记到访后，谁需要知道有人在等候？我们用虚构的样本逐步测试交接。'),
    }

    def division(key, kind, title, description, cta, body, poster):
        slug = 'unit-' + key
        request = f'{route("contact")}?type={kind}&amp;ref={slug}'
        content = f'''<article class="ru ru-{key}">
          <div class="ru-wrap">
            <div class="ru-path"><a href="{route('group')}">{group}</a></div>
            <div class="ru-title"><h1>{title}</h1><p>{description}</p></div>
            {body}
            <section class="ru-ai"><h2>{prompts[key]}</h2><p>{assists[key]}</p></section>
            <div class="ru-exit"><a class="ru-cta" href="{request}">{cta}</a>
               {textlink(route('contact')+'?type=product&amp;ref=unit-digital', L('Plan an app','ابدأ تطبيق','咨询应用')) if key=='digital' else ''}
               {textlink(route('group'), L('All teams','كل فرق رسمي','所有团队'))}</div>
          </div></article>'''
        b.page(slug, title, description, content, og=poster,
               extra='<link rel="stylesheet" href="/units.css">')

    # Two related frames. The cuts are linked to their individual case studies.
    pair = [
        ('haval', 'blue.jpg', L('HAVAL Jolion Pro','HAVAL Jolion Pro','哈弗 Jolion Pro'),
         L('A headlight fills the frame before the cut to the side mirror.',
           'نور الفانوس بيملا الكادر قبل ما نقطع للمراية الجانبية.',
           '车灯照亮画面，接着切到后视镜。')),
        ('morshedy', 'morshedy.webp', L('Morshedy Group','مجموعة المرشدي','Morshedy 集团'),
         L('A row of lights lets the eye travel the length of a façade at night.',
           'نفس الضوء هنا بياخد عينك على امتداد الواجهة بالليل.',
           '夜幕下，一排灯光引导视线沿着建筑立面移动。')),
    ]
    frames = ''.join(f'''<a class="ru-shot" href="{route('case-'+slug)}">
        {loop(slug, poster)}<h2>{title}</h2><p>{note}</p>
        <span class="ru-link">{L('Read the case study','شوف تفاصيل المشروع','查看案例')}</span></a>'''
                     for slug, poster, title, note in pair)
    films = f'''<div class="ru-pair">{frames}</div><div class="ru-more">
        {textlink(route('works'), L('Explore the film archive','تصفّح كل الأفلام','浏览影片库'))}
        {textlink(route('production'), L('Production in Egypt and China','الإنتاج في مصر والصين','埃及和中国的制片服务'))}</div>'''
    films += index(L('Making a film','من الفكرة للشاشة','影片制作'), [
        (L('Treatment','المعالجة','创意提案'),
         L('We choose the image that carries the idea, then plan its rhythm, locations and shot list.',
           'بنختار الصورة اللي هتوصّل الفكرة، ومنها بنحدّد الإيقاع والمواقع وقائمة اللقطات.',
           '先找到承载创意的画面，再确定节奏、场地和镜头清单。')),
        (L('Production','التصوير','拍摄'),
         L('Direction, casting, crew and lighting come together on set. We frame for the cinema screen and the phone in the same shoot.',
           'بنجهّز فريق التصوير والكاست والإضاءة، وبنحسب كادر الشاشة الكبيرة وكادر الموبايل من وقت التصوير.',
           '统筹导演、选角、团队和灯光，拍摄时同时考虑大银幕和手机的构图。')),
        (L('Post','ما بعد التصوير','后期'),
         L('We edit, grade and mix the sound, then cut versions to the length and shape of each placement.',
           'بنشتغل على المونتاج والألوان ومكساج الصوت، وبنسلّم نسخ بمدة ومقاس كل منصة.',
           '完成剪辑、调色和混音，再按各渠道的时长及画幅交付版本。')),
    ])
    division('films', 'film', L('RASMY Films','رسمي فيلمز','RASMY 影业'),
             L('We direct and produce commercials, brand films and music videos. See how light guides the eye in two very different scenes.',
               'بنخرج وننتج إعلانات وأفلام للعلامات التجارية وكليبات. شوف إزاي الضوء بيوجّه عينك في مشهدين مختلفين.',
               '我们执导并制作广告、品牌影片和音乐视频。看看光线如何在两个不同场景里引导视线。'),
             L('Plan a film','حضّر لفيلمك','筹备影片'), films, 'morshedy.webp')

    # A sample programming week is explicitly distinguished from live campaign output.
    schedule = [
        (L('Sun','الأحد','周日'), L('Short film','فيديو قصير','短片'),
         L('Open the door. Follow a passenger from the first step to their seat.',
           'الباب يفتح، ونتابع الراكب من أول خطوة لحد ما يقعد مكانه.',
           '车门打开，跟随一位乘客从上车到入座。')),
        (L('Tue','الثلاثاء','周二'), L('Carousel','بوست صور','多图帖子'),
         L('Put the seating layouts side by side. One difference per slide.',
           'نحط توزيع الكراسي في الموديلين جنب بعض، وكل صورة توضّح فرق واحد.',
           '并排展示两款车型的座位布局，每页只讲一个区别。')),
        (L('Thu','الخميس','周四'), L('Stories','ستوري','限时动态'),
         L('Answer a question about capacity and link straight to the model comparison.',
           'نجاوب على سؤال عن عدد الركاب ونفتح للعميل صفحة المقارنة مباشرة.',
           '回答载客量问题，引导用户直接进入车型对比页。')),
    ]
    calendar = ''.join(f'<li><span>{day}</span><div><h3>{form}</h3><p>{sentence}</p></div></li>'
                       for day, form, sentence in schedule)
    studio = f'''<section class="ru-calendar"><div>
          {loop('king','king-site.jpg')}
          <p class="ru-film-note">{L('Studio lighting study · AI-generated video','تجربة إضاءة استوديو · فيديو مولّد بالذكاء الاصطناعي','影棚灯光测试 · AI 生成视频')}</p>
          <div class="ru-more">{textlink(route('case-king-long'), L('King Long Egypt case study','قصة كينج لونج مصر','金龙埃及案例'))}</div>
        </div><div class="ru-sheet"><div class="ru-kicker">{L('King Long · Sample content calendar','كينج لونج · نموذج لجدول المحتوى','金龙 · 内容日历示例')}</div>
        <h2>{L('A week on board','أسبوع جوّه العربية','车厢里的一周')}</h2>
        <ol>{calendar}</ol></div></section>'''
    studio += index(L('The monthly cycle','شغل كل شهر','每月工作'), [
        (L('Brand & voice','الهوية ونبرة الكلام','品牌与语调'),
         L('We set the visual language, message and tone so a post, a reply and a campaign feel like the same brand.',
           'بنحدّد شكل البراند ورسالته وطريقة كلامه، عشان البوست والرد والحملة يطلعوا بنفس الشخصية.',
           '确定视觉语言、核心信息和表达语气，让每条帖子、回复和广告都有统一的品牌个性。')),
        (L('Editorial calendar','خطة النشر','内容规划'),
         L('Each entry pairs an audience question with a format, a draft, a design and a date for approval.',
           'كل فكرة في الجدول بتبدأ بسؤال من الجمهور، ومعاها شكل المحتوى والنص والتصميم وموعد المراجعة.',
           '从受众的问题出发，为每条内容确定形式、文案、设计和审核日期。')),
        (L('Social management','إدارة السوشيال','社交媒体管理'),
         L('We publish, follow the replies and carry recurring questions into the next round of writing and design.',
           'بننشر ونتابع الردود، وبنحوّل الأسئلة اللي بتتكرر لأفكار كتابة وتصميم في الشهر اللي بعده.',
           '发布并跟进评论，把高频问题带入下一轮文案与设计。')),
    ])
    division('studio', 'social', L('RASMY Studio','استوديو رسمي','RASMY 创意工作室'),
             L('Brand identities, campaigns and day-to-day social content. A single customer question can shape a whole week of work.',
               'بنصمّم هويات وحملات وبندير محتوى السوشيال يوم بيوم. سؤال واحد من عميل ممكن يبقى فكرة أسبوع كامل.',
               '品牌设计、整合传播与日常社交内容。一个客户问题，就能串起一周的选题。'),
             L('Plan a campaign','خطّط لحملتك','策划活动'), studio, 'king-site.jpg')

    digital = f'''<section class="ru-digital-work">
      <a class="ru-screens" href="{route('case-king-long')}">
        <img src="/king-site.jpg" width="1440" height="900" fetchpriority="high" alt="{escape(L('King Long Egypt desktop homepage','الرئيسية لموقع كينج لونج مصر على الكمبيوتر','金龙埃及网站桌面版首页'))}">
        <img src="/king-compare.jpg" width="390" height="844" alt="{escape(L('Model comparison on mobile','مقارنة الموديلات على الموبايل','手机版车型对比'))}">
      </a><div class="ru-more"><h2>{L('King Long Egypt','كينج لونج مصر','金龙埃及')}</h2>
      {textlink(route('case-king-long'), L('Explore the customer journey','شوف رحلة العميل','了解客户旅程'))}</div></section>'''
    digital += index(L('From search to enquiry','من البحث للتواصل','从搜索到咨询'), [
        (L('Map the decision','فهم قرار الشراء','梳理决策过程'),
         L('A fleet buyer needs to compare capacity, engines and equipment. We organise the catalogue around those choices.',
           'مسؤول الأسطول محتاج يقارن عدد الركاب والمحركات والتجهيزات. رتّبنا الكتالوج على أساس الاختيارات دي.',
           '车队采购人员需要比较载客量、发动机和配置。我们以这些选择为线索组织产品目录。')),
        (L('Design & build','التصميم والبرمجة','设计与开发'),
         L('We prototype the journey on a phone, then build the pages, app screens and back-end services the project needs.',
           'بنجرّب نموذج تفاعلي على الموبايل، وبعدها بنبرمج صفحات الويب وشاشات التطبيق والخدمات الخلفية حسب احتياج المشروع.',
           '在手机上测试交互原型，再按项目需求开发网页、应用界面和后台服务。')),
        (L('Launch & care','الإطلاق والمتابعة','上线与维护'),
         L('We test speed, forms and navigation on real devices, deploy the website or submit the app to stores, then monitor and update it.',
           'بنختبر السرعة والنماذج والتنقّل على أجهزة فعلية، وبعدها بننشر الموقع أو بنقدّم التطبيق للمتاجر ونتابع الأداء والتحديثات.',
           '在真机上测试速度、表单和导航，部署网站或向应用商店提交应用，随后跟踪性能并持续更新。')),
    ])
    division('digital', 'web', L('RASMY Digital','رسمي ديجيتال','RASMY 数字体验'),
             L('Websites and mobile apps, from the first sketch to launch. For King Long Egypt’s website, we brought two vehicles side by side on a phone.',
               'بنصمّم ونبرمج مواقع وتطبيقات موبايل من الفكرة للنشر. في موقع كينج لونج مصر، خلّينا العميل يقدر يقارن عربيتين على شاشة موبايل.',
               '从构思到上线，我们设计和开发网站与移动应用。金龙埃及网站让用户在手机上并排比较两款车。'),
             L('Plan a website','ابدأ موقع','咨询网站'), digital, 'king-site.jpg')

    lab_art = 'rasmy-lab-ai-film-001.webp'
    labs = f'''<section class="ru-concept">
      <a class="ru-pan" href="{route('lab')}"><img src="/{lab_art}" width="1586" height="992" fetchpriority="high"
         alt="{escape(L('A silver car between the pyramids and the Shanghai skyline at dusk','سيارة فضية بين الأهرامات وأبراج شنغهاي وقت الغروب','暮色中的银色轿车，远处是金字塔和上海天际线'))}"></a>
      <div class="ru-more"><div><div class="ru-kicker">{L('Independent AI concept study','تجربة مستقلة بالذكاء الاصطناعي','独立 AI 概念研究')}</div>
        <h2>{L('Cairo × Shanghai 2050','القاهرة × شنغهاي ٢٠٥٠','开罗 × 上海 2050')}</h2></div>
        {textlink(route('lab'),L('Inside the experiment','شوف التجربة','探索实验'))}</div></section>'''
    labs += index(L('Before the shoot','قبل التصوير','开拍之前'), [
        (L('AI concepts','تجارب الذكاء الاصطناعي','AI 概念'),
         L('What if two skylines shared a river? We test atmosphere and framing with approved references and label generated imagery.',
           'لو مدينتين اتقابلوا على نهر واحد، شكل الكادر يبقى إيه؟ بنجرّب الجو والإضاءة بمراجع متفق عليها، وبنوضّح الصور المولّدة.',
           '如果两座城市共用一条河，会是什么画面？我们使用获准的参考素材测试氛围与构图，并标明生成图像。')),
        (L('3D previsualisation','تصوّر ثلاثي الأبعاد','三维预演'),
         L('We block out the set and rehearse the lens, camera height and path before committing to a build.',
           'بنبني نموذج مبسّط للموقع ونجرّب العدسة وارتفاع الكاميرا ومسار حركتها قبل تنفيذ الديكور.',
           '用简化的三维场景预演镜头、机位高度和运动路径，再决定如何搭景。')),
        (L('CGI & compositing','الجرافيكس والدمج','CGI 与合成'),
         L('A test frame lets us check shadows, reflections and scale where a rendered object meets a filmed location.',
           'بنجرب كادر واحد عشان نراجع الظل والانعكاس والحجم لما نركّب عنصر ثلاثي الأبعاد على مكان متصوّر.',
           '先用一帧测试渲染物体与实拍场景结合时的阴影、反射和比例。')),
    ])
    division('labs', 'ailab', L('RASMY Labs','معمل رسمي','RASMY 实验室'),
             L('AI, 3D and CGI for directors and design teams. We test a shot while there’s still time to change it.',
               'بنجرب اللقطة مع المخرجين وفرق التصميم بالذكاء الاصطناعي والـ3D والـCGI، وإحنا لسه نقدر نغيّرها.',
               '为导演与设计团队提供 AI、三维和 CGI 试验，在拍摄方案确定前验证镜头。'),
             L('Test a visual idea','جرّب فكرة بصرية','测试视觉创意'), labs, lab_art)

    def study(n):
        samples = [
            [(L('Lesson','الدرس','课程'),L('Choose a lesson from the curriculum','اختار درس من المنهج','从大纲选择课程')),
             (L('Attendance','الحضور','考勤'),L('Record who came to the meeting','سجّل مين حضر الاجتماع','记录到场情况')),
             (L('Follow-up','الافتقاد','跟进'),L('See who missed the meeting','شوف مين غاب ومحتاج متابعة','查看缺席和待跟进情况'))],
            [(L('Booking','الحجز','预约'),L('Reserve a time slot','احجز ميعاد الزيارة','选择预约时间')),
             (L('Arrival','الوصول','到访'),L('Let the next team know the visitor is here','بلّغ الفريق بوصول الزائر','通知团队访客已到')),
             (L('Next visit','المتابعة','复访'),L('Arrange the follow-up','حدّد ميعاد المتابعة','安排下次跟进'))]
        ]
        caption=L('Example workflow','مثال لخطوات الاستخدام','流程示例')
        rows=''.join(f'<li><small dir="ltr">0{i+1}</small><span>{title}</span><span>{description}</span></li>' for i,(title,description) in enumerate(samples[n]))
        return f'<div class="ru-flow"><div>{caption}</div><ol>{rows}</ol></div>'

    studies = [
        (L('Kenisty','كنيستي','Kenisty'), L('Church education · SaaS','التعليم الكنسي · برنامج سحابي','教会教育 · SaaS'),
         L('A teacher prepares a lesson from the curriculum, takes attendance and sees who needs a follow-up before the next class.',
           'الخادم بيحضّر الدرس من المنهج، ويسجّل الحضور، ويعرف مين محتاج متابعة قبل الاجتماع الجاي.',
           '老师可以按课程大纲备课、记录出勤，并在下次上课前查看需要跟进的事项。'),
         'https://churchos-seven.vercel.app/', L('Visit Kenisty','افتح كنيستي','访问 Kenisty')),
        ('VELTRA', L('Clinic operations · In development','تشغيل العيادات · قيد التطوير','诊所运营 · 开发中'),
         L('We’re building a system for clinic teams to coordinate bookings, reception and follow-up visits. We’re exploring how the same approach could work in hospitality.',
           'بنطوّر نظام بيربط الحجز بالاستقبال والمتابعة بعد الزيارة في العيادات. وبندرس إزاي نفس الفكرة ممكن تخدم فرق الضيافة.',
           '我们在开发连接预约、前台和诊后跟进的诊所系统，也在探索同类流程在酒店服务中的应用。'),
         route('contact')+'?type=product&amp;ref=unit-products', L('Ask about VELTRA','اسأل عن VELTRA','咨询 VELTRA')),
    ]
    products = '<div class="ru-pair">' + ''.join(
        f'''<section class="ru-product"><div class="ru-graphic">{study(i)}</div>
        <div class="ru-kicker">{category}</div><h2 dir="auto">{name}</h2><p>{copy}</p>{textlink(href,label)}</section>'''
        for i,(name,category,copy,href,label) in enumerate(studies)) + '</div>'
    division('products', 'product', L('RASMY Products','منتجات رسمي','RASMY 软件产品'),
             L('We build software around the work teams repeat every day, from planning a lesson to following up after a visit.',
               'بنبني برامج حوالين الشغل اللي الفرق بتكرّره كل يوم، من تحضير درس لحد المتابعة بعد زيارة.',
               '围绕团队每天重复的工作开发软件，从课程准备到诊后跟进。'),
             L('Discuss a product','اتكلّم معانا عن منتج','咨询产品'), products, 'section1-image.webp')



