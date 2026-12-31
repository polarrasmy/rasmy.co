"""King Long Egypt / RASMY Group case study."""


def render(b):
    L = b.L
    title = L("King Long Egypt", "كينج لونج مصر", "金龙汽车埃及")
    desc = L(
        "We designed and built King Long Egypt’s website in Arabic, English and Chinese. We also manage the brand’s social channels and content calendar.",
        "صمّمنا وطوّرنا موقع كينج لونج مصر بالعربي والإنجليزي والصيني، وبندير حسابات السوشيال ميديا وبنخطط للمحتوى.",
        "我们为金龙汽车埃及设计和开发了阿拉伯语、英语和中文网站，同时负责社交媒体运营和内容排期。",
    )
    kl15 = L("King Long 15", "كينج لونج ١٥", "金龙 15")
    ko16 = L("Kingo 16", "كينجو ١٦", "Kingo 16")
    plan = [
        (
            L("Sunday", "الأحد", "周日"),
            L("Short film", "فيديو قصير", "短视频"),
            L("Does that include the driver?", "العدد ده بالسواق؟", "座位数包含司机吗？"),
            L(
                "Count the empty seats as the team boards. Hold on the last one, then cut to the driver turning the key.",
                "نعدّ الكراسي الفاضية مع كل موظف بيركب. نقف لحظة عند آخر كرسي، ونقطع على السواق وهو بيدوّر العربية.",
                "员工依次上车，空位逐个减少。镜头停在最后一个座位，再切到司机转动钥匙的画面。",
            ),
        ),
        (
            L("Tuesday", "الثلاثاء", "周二"),
            L("Carousel", "بوست صور", "多图帖子"),
            L("Fifteen people on one shift.", "وردية فيها ١٥ موظف.", "一个班次，15 名员工。"),
            L(
                "Show the same team beside each model. One person still needs a lift in the King Long 15. The Kingo 16 takes all fifteen.",
                "نحط نفس الفريق جنب كل موديل. في كينج لونج ١٥ لسه فيه موظف محتاج توصيلة. في كينجو ١٦ الـ١٥ كلهم راكبين.",
                "让同一组员工分别试乘两款车。金龙 15 有一人坐不下，换成 Kingo 16 则 15 人正好坐满。",
            ),
        ),
        (
            L("Thursday", "الخميس", "周四"),
            L("Story", "ستوري", "限时动态"),
            L("How many travel together?", "كام واحد بيركب في نفس المشوار؟", "每趟有多少人同行？"),
            L(
                "Ask for a headcount, then link to the staff transport calculator. A fleet buyer can take the vehicle count straight into a quote request.",
                "نسأل عن عدد الموظفين في الرحلة ونحط لينك حاسبة نقل الموظفين. مسؤول الأسطول يقدر يكمّل طلب عرض السعر بعدد العربيات اللي حسبه.",
                "先询问单趟乘车人数，再链接到员工通勤计算器。车队负责人可以把计算出的车辆数量直接带入询价单。",
            ),
        ),
    ]
    entries = "".join(
        f'''<details name="kg-week"{' open' if not i else ''}>
        <summary><span class="kg-day">{day}</span><span class="kg-format">{format_}</span>
        <strong>{question}</strong><i aria-hidden="true"></i></summary>
        <p>{action}</p></details>'''
        for i, (day, format_, question, action) in enumerate(plan)
    )
    # Show capacity, not a physical seat map. Each label includes the result
    # for assistive technology even when the pictogram is out of view.
    people = '<i></i>' * 15
    body = f'''
    <article class="kg">
      <header class="kg-head">
        <div>
          <span class="kg-kicker">{L("Case study  /  Web & social", "دراسة حالة  /  مواقع وسوشيال ميديا", "项目案例  /  网站与社交媒体")}</span>
          <h1>{title}</h1>
        </div>
        <p>{L("Can a team of 15 take one van?", "وردية فيها ١٥ موظف. يركبوا عربية واحدة؟", "15 名员工能同乘一辆车吗？")}</p>
      </header>

      <section class="kg-numbers" aria-label="{L("Project by the numbers", "المشروع بالأرقام", "项目数据")}">
        <span class="kg-kicker">{L("By the numbers", "المشروع بالأرقام", "项目数据")}</span>
        <ul>
          <li><b dir="ltr">38</b><span>{L("pages in each language", "صفحة في كل لغة", "每种语言的页面数")}</span></li>
          <li><b dir="ltr">3</b><span>{L("languages: Arabic, English, Chinese", "لغات: عربي وإنجليزي وصيني", "种语言：阿拉伯语、英语、中文")}</span></li>
          <li><b dir="ltr">114</b><span>{L("page addresses in the sitemap", "عنوان صفحة في خريطة الموقع", "站点地图中的页面地址")}</span></li>
          <li><b dir="ltr">2</b><span>{L("models compared seat by seat", "موديل متقارنين كرسي بكرسي", "款车型逐座对比")}</span></li>
        </ul>
        <a class="kg-live" href="https://kinglongegypt.com/v2" rel="noopener">{L("Visit the live site", "شوف الموقع شغّال", "访问上线网站")} <span dir="ltr">kinglongegypt.com</span> ↗</a>
      </section>



      <section class="kg-site">
        <div class="kg-copy">
          <span class="kg-kicker">{L("01  /  The website", "٠١  /  الموقع", "01  /  网站")}</span>
          <h2>{L("One showroom in three languages.", "معرض واحد بثلاث لغات.", "三种语言，同一个展厅。")}</h2>
          <p>{desc}</p>
          <p>{L("Buyers can change the lighting, inspect the cabin and download a brochure in their language. When they ask for a quote on WhatsApp, the message already names the variant they chose.", "العميل يقدر يغيّر الإضاءة ويشوف العربية من جوّه وينزّل البروشور بلغته. ولما يطلب عرض سعر على واتساب، بيلاقي النسخة اللي اختارها مكتوبة في الرسالة.", "访客可以切换光线、查看车厢，下载所选语言的车型手册。在 WhatsApp 上发起询价时，消息会带上所选配置。")}</p>
        </div>
        <figure>
          <a class="kg-screen" href="/king-site.jpg" target="_blank" rel="noopener">
            <img src="/king-site.jpg" alt="{L("Arabic desktop homepage for the Kingo 16", "الصفحة الرئيسية بالعربي على الكمبيوتر وفيها كينجو ١٦", "Kingo 16 阿拉伯语桌面首页")}" width="1440" height="900" fetchpriority="high" decoding="async">
            <span>{L("Enlarge homepage", "كبّر صورة الرئيسية", "放大首页截图")} <b aria-hidden="true">＋</b></span>
          </a>
        </figure>
      </section>

      <section class="kg-compare">
        <div class="kg-demo">
          <span class="kg-kicker">{L("02  /  Model comparison", "٠٢  /  مقارنة الموديلات", "02  /  车型对比")}</span>
          <h2>{L("Does 15 include the driver?", "الـ١٥ دول بالسواق؟", "15 座，算司机吗？")}</h2>
          <p>{L("If 15 employees share a ride, one seat changes the whole booking. We put total seats and passenger capacity on separate lines in the comparison table.", "لو عندك ١٥ موظف في وردية واحدة، كرسي واحد يغيّر اختيار العربية. عشان كده فصلنا في جدول المقارنة بين عدد الكراسي كلها وعدد الركاب من غير السواق.", "如果有 15 名员工同时通勤，一个座位就能改变选车决定。我们把总座位数和除司机外的乘客数分成两行显示。")}</p>
          <fieldset>
            <legend>{L("Choose a model to count passengers", "اختار موديل وشوف عدد الركاب", "选择车型，查看乘客人数")}</legend>
            <input id="kg-15" name="kg-model" type="radio" checked>
            <label for="kg-15">{kl15}<span class="kg-sr">{L("14 passengers and a driver", "١٤ راكب وسواق", "14 位乘客和 1 名司机")}</span></label>
            <input id="kg-16" name="kg-model" type="radio">
            <label for="kg-16">{ko16}<span class="kg-sr">{L("15 passengers and a driver", "١٥ راكب وسواق", "15 位乘客和 1 名司机")}</span></label>
            <div class="kg-count" aria-hidden="true">
              <div class="kg-people">{people}<i class="kg-driver"></i></div>
              <span class="kg-short">{L("14 passengers", "١٤ راكب", "14 位乘客")}</span>
              <span class="kg-long">{L("15 passengers", "١٥ راكب", "15 位乘客")}</span>
              <span class="kg-plus">{L("+ 1 driver", "+ سواق", "+ 1 名司机")}</span>
            </div>
          </fieldset>
        </div>
        <figure class="kg-phone">
          <a href="/king-compare.jpg" target="_blank" rel="noopener">
            <img src="/king-compare.jpg" alt="{L("Mobile comparison of King Long 15 and Kingo 16, showing seating and passenger counts separately", "جدول المقارنة على الموبايل بين كينج لونج ١٥ وكينجو ١٦ وعدد المقاعد والركاب لكل موديل", "手机端两款车型对比，分行展示总座位数和乘客人数")}" width="390" height="844" loading="lazy" decoding="async">
          </a>
          <figcaption>{L("Mobile comparison · Open full size", "مقارنة الموبايل · افتح الصورة كاملة", "手机版车型对比 · 查看原图")}</figcaption>
        </figure>
      </section>

      <figure class="kg-reel">
        <div class="kg-frame"><video class="gr-loop" muted playsinline loop preload="none" poster="/king-site.jpg" data-file="/king.mp4"></video></div>
        <figcaption>{L("Studio lighting study · AI-generated video", "تجربة إضاءة استوديو · فيديو مولّد بالذكاء الاصطناعي", "影棚灯光测试 · AI 生成视频")}</figcaption>
      </figure>

      <section class="kg-social">
        <div class="kg-brief">
          <div>
            <span class="kg-kicker">{L("03  /  Social media", "٠٣  /  السوشيال ميديا", "03  /  社交媒体")}</span>
            <h2>{L("One question, a week of stories.", "سؤال واحد، أسبوع محتوى.", "一个问题，一周的内容。")}</h2>
          </div>
          <p>{L("Here’s a sample week for the content calendar we manage. Each format tackles a different part of the seating question. These are proposed posts.", "إحنا بندير الحسابات وبنحضّر تقويم المحتوى. دي أفكار مقترحة لأسبوع واحد، كل منشور فيه بياخد سؤال عدد الركاب من زاوية مختلفة.", "我们运营社交账号并制定内容排期。以下是一周的创意提案，用三种形式从不同角度回答乘车人数的问题。")}</p>
        </div>
        <div class="kg-week">{entries}</div>
      </section>

      <nav class="kg-end" aria-label="{L("Project links", "روابط المشروع", "项目链接")}">
        <a class="kg-cta" href="{b.route('contact')}?type=web&amp;ref=king">{L("Plan your website", "خلّينا نخطط لموقعك", "规划您的网站")}</a>
        <a class="kg-next" href="{b.route('case-haval')}">
          <img src="/blue.jpg" alt="" loading="lazy" decoding="async">
          <span><small>{L("Next case study", "دراسة الحالة الجاية", "下一个案例")}</small><strong dir="ltr">HAVAL Jolion Pro</strong></span>
          {L("→", "←", "→")}
        </a>
      </nav>
    </article>'''
    b.page("case-king-long", title, desc, body, og="king-site.jpg", extra='<link rel="stylesheet" href="/king.css">')

