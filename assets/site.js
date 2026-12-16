// RASMY inner pages: language switch (English, Arabic, Chinese), scroll reveals.
// English lives in the HTML itself, so the pages read fully without JavaScript.
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");

  var T = {
    ar: {
      "skip": "انتقل إلى المحتوى",
      "nav.services": "الخدمات", "nav.work": "الأعمال", "nav.digital": "ديجيتال", "nav.labs": "لابس", "nav.about": "عن رسمي", "nav.cta": "احجز موعدك",
      "footer.line": "رسمي · إنتاج أفلام وحلول رقمية، القاهرة × الصين",
      "band.t1": "هل تفكر في فيلم؟", "band.t2": "لنخطط له معًا.",
      "band.lead": "سبعة أسئلة قصيرة، في دقيقة تقريبًا، ويرد عليك بولا بنفسه.",
      "band.cta": "احجز موعدك",
      "go.work": "شاهد الأعمال",

      "s.title": "الخدمات · رسمي",
      "s.micro": "الخدمات",
      "s.h1a": "إنتاج أفلام،", "s.h1b": "أينما كانت القصة.",
      "s.lead": "يخطط رسمي للأفلام ويصورها وينهيها للعلامات التجارية، في مصر وخارجها وفي الصين، بفريق صغير جاهز للسفر.",
      "s.where.a": "أين نصوّر،", "s.where.b": "وإلى أي مدى نذهب.",
      "s.where.p": "يبقى مسؤول واحد من رسمي مع الفيلم من أول مكالمة حتى النسخة النهائية، أينما كان التصوير.",
      "eg.t": "مصر", "eg.p": "القاهرة والبحر الأحمر والساحل وما بعدها. المواقع والتصاريح والفريق والمعدات، من البداية للنهاية.",
      "ab.t": "خارج مصر", "ab.p": "نسافر بفريق صغير ومعدات تصوير خاصة بنا، ونعمل مع فرق محلية حين يكون ذلك أفضل.",
      "cn.t": "الصين", "cn.p": "تصوير في الصين بخبرة على الأرض في بكين وقوانغتشو وتشيوانتشو، وقصة بين مصر والصين نرويها.",
      "tr.t": "جاهزون للسفر", "tr.p": "أخبرنا بالمكان والموعد، ونخطط للسفر والمعدات والجدول حول يوم التصوير.",
      "s.make.a": "ماذا نصنع،", "s.make.b": "من تصوير حقيقي.",
      "mk.auto.t": "أفلام السيارات", "mk.auto.p": "سيارات في الحركة وتفاصيل المنتج وأفلام الإطلاق، ومنها HAVAL H6 HEV و Jolion Pro.",
      "mk.re.t": "العقارات والضيافة", "mk.re.p": "أماكن يرغب الناس في العيش والإقامة فيها: TRUMP by DAR Global، وعقار مرتبط بـ Fendi، و Villa Kavali.",
      "mk.dest.t": "الوجهات والسياحة", "mk.dest.p": "مدن وثقافات على الشاشة، من تشيوانتشو إلى شنغهاي والقاهرة.",
      "mk.brand.t": "العلامات والفعاليات", "mk.brand.p": "أفلام للعلامات التجارية وفعاليات حية، من مجموعة المرشدي إلى حفل شكون.",
      "s.how.a": "كيف يُصنع الفيلم،", "s.how.b": "في أربع خطوات واضحة.",
      "st1.t": "الهدف والنطاق", "st1.p": "الهدف والجمهور والسوق والموعد ونطاق الميزانية.",
      "st2.t": "الفكرة والخطة", "st2.p": "الاتجاه الإبداعي والمراجع والنطاق وخطة الإنتاج.",
      "st3.t": "الفريق والتصوير", "st3.p": "الممثلون والمواقع والترتيبات ويوم التصوير.",
      "st4.t": "المونتاج والتسليم", "st4.p": "المونتاج والألوان والصوت والنسخ والملفات النهائية.",

      "d.title": "رسمي ديجيتال · رسمي",
      "d.micro": "رسمي ديجيتال",
      "d.h1a": "مواقع وأنظمة،", "d.h1b": "بعين صانع أفلام.",
      "d.lead": "يصمم رسمي ديجيتال ويبني مواقع وأدوات وأتمتة للعلامات التي تهتم بكيف تظهر. نفس الاهتمام الذي نضعه في أفلامنا، مصنوع ليعمل كل يوم.",
      "d.what.a": "ماذا نبني،", "d.what.b": "ثلاثة أنواع من العمل.",
      "web.t": "المواقع", "web.p": "مواقع سريعة وواضحة تبيع المنتج وتبدو فاخرة على كل شاشة. موقع كينج لونج مصر واحد مما بنيناه.", "web.go": "زيارة كينج لونج مصر",
      "auto.t": "الأتمتة", "auto.p": "خطوات عمل توفر على الفريق ساعات: قوائم العملاء والتقارير والفواتير والمتابعات تعمل وحدها.",
      "prod.t": "منتجات", "prod.p": "نبني أيضًا منتجاتنا الخاصة مثل كنيستي و VELTRA. هذا هو رسمي لابس.", "prod.go": "اكتشف لابس",
      "d.how.a": "كيف نعمل،", "d.how.b": "البحث أولًا، ثم كل تفصيلة.",
      "ds1.t": "البحث", "ds1.p": "ماذا يفعل الأفضل في مجالك، قبل أن نصمم أي شيء.",
      "ds2.t": "التصميم", "ds2.p": "كل شاشة وزر وكلمة في مكانها عن قصد.",
      "ds3.t": "البناء", "ds3.p": "سريع ومتجاوب، ونجرّبه على الهاتف واللابتوب.",
      "ds4.t": "نبقى معك", "ds4.p": "نستمر في تحسينه بعد الإطلاق.",

      "l.title": "رسمي لابس · رسمي",
      "l.micro": "رسمي لابس",
      "l.h1a": "منتجات نبنيها", "l.h1b": "ونملكها.",
      "l.lead": "لابس هو المكان الذي يبني فيه رسمي منتجاته الخاصة. كل منتج يبدأ من حاجة حقيقية رأيناها عن قرب.",
      "k.tag": "خدمة الكنيسة", "k.t": "كنيستي", "k.p": "تطبيق لخدمة الكنيسة بالعربية أولًا: الحضور والافتقاد ودروس مدارس الأحد والصلوات، على هاتف الخادم، حتى دون إنترنت.", "k.go": "زيارة كنيستي",
      "v.tag": "الرعاية الصحية", "v.t": "VELTRA", "v.p": "نظام هادئ لإدارة العيادات: المواعيد وملف المريض والروشتات والتحاليل والفواتير في مكان واحد. نفتحه للعيادات على دفعات.", "v.go": "زيارة VELTRA",
      "ai.tag": "فيلم بالذكاء الاصطناعي", "ai.t": "فيلم تجريبي 001", "ai.p": "تجربة لاستخدام الذكاء الاصطناعي بأمانة داخل إنتاج حقيقي: الفكرة والشكل والحركة، والتشطيب باليد.", "ai.go": "شاهده في الصفحة الرئيسية",
      "l.why.a": "لماذا نبني منتجات،", "l.why.b": "حتى يضيف كل مشروع للذي بعده.",
      "l.why.p": "عمل العملاء يغطي اليوم، والمنتجات تبني شيئًا يبقى. وكل درس من مشروع يذهب إلى المشروع التالي."
    },
    zh: {
      "skip": "跳到正文",
      "nav.services": "服务", "nav.work": "作品", "nav.digital": "数字", "nav.labs": "实验室", "nav.about": "关于", "nav.cta": "预约档期",
      "footer.line": "RASMY · 影视制作与数字服务，开罗 × 中国",
      "band.t1": "有影片的想法吗？", "band.t2": "我们一起规划。",
      "band.lead": "七个简短问题，大约一分钟，Pola 会亲自回复你。",
      "band.cta": "预约档期",
      "go.work": "查看作品",

      "s.title": "服务 · RASMY",
      "s.micro": "服务",
      "s.h1a": "影视制作，", "s.h1b": "故事在哪里，我们就在哪里。",
      "s.lead": "RASMY 为品牌策划、拍摄并完成影片，在埃及、埃及以外和中国，精干团队随时出发。",
      "s.where.a": "我们在哪里拍摄，", "s.where.b": "能走多远。",
      "s.where.p": "无论在哪里拍摄，从第一通电话到最终母版，都由一位 RASMY 负责人全程跟进。",
      "eg.t": "埃及", "eg.p": "开罗、红海、北海岸及更远的地方。场地、许可、团队和器材，一站式处理。",
      "ab.t": "埃及以外", "ab.p": "我们带着精干团队和自有摄影器材出行，在合适时与当地团队合作。",
      "cn.t": "中国", "cn.p": "在中国拍摄，拥有北京、广州和泉州的实地经验，讲述埃及与中国之间的故事。",
      "tr.t": "随时出发", "tr.p": "告诉我们地点和日期，我们围绕拍摄安排行程、器材和日程。",
      "s.make.a": "我们拍什么，", "s.make.b": "来自真实的拍摄。",
      "mk.auto.t": "汽车影片", "mk.auto.p": "行驶中的汽车、产品细节与发布影片，包括 HAVAL H6 HEV 和 Jolion Pro。",
      "mk.re.t": "地产与酒店", "mk.re.p": "人们向往居住和停留的地方：TRUMP by DAR Global、Fendi 相关地产、Villa Kavali。",
      "mk.dest.t": "目的地与旅游", "mk.dest.p": "银幕上的城市与文化，从泉州到上海和开罗。",
      "mk.brand.t": "品牌与现场活动", "mk.brand.p": "品牌影片与现场活动，从 Morshedy Group 到 Shkoon 音乐会。",
      "s.how.a": "一部影片如何诞生，", "s.how.b": "清晰的四个步骤。",
      "st1.t": "需求与范围", "st1.p": "目标、受众、市场、时间和预算范围。",
      "st2.t": "创意与计划", "st2.p": "创意方向、参考、范围和制作计划。",
      "st3.t": "团队与拍摄", "st3.p": "演员、场地、后勤与拍摄本身。",
      "st4.t": "后期与交付", "st4.p": "剪辑、调色、声音、版本和最终母版。",

      "d.title": "RASMY 数字 · RASMY",
      "d.micro": "RASMY 数字",
      "d.h1a": "网站与系统，", "d.h1b": "带着电影人的眼光。",
      "d.lead": "RASMY 数字为在意自身形象的品牌设计和开发网站、工具与自动化。和我们的影片一样用心，并且每天都能可靠运行。",
      "d.what.a": "我们做什么，", "d.what.b": "三类工作。",
      "web.t": "网站", "web.p": "快速、清晰、能卖产品的网站，在每块屏幕上都显得高级。King Long 埃及官网就是我们做的。", "web.go": "访问 King Long 埃及",
      "auto.t": "自动化", "auto.p": "为团队节省时间的流程：客户名单、报告、发票和跟进自动运行。",
      "prod.t": "自有产品", "prod.p": "我们也开发自己的产品，比如 Kenisty 和 VELTRA，这就是 RASMY 实验室。", "prod.go": "了解实验室",
      "d.how.a": "我们如何工作，", "d.how.b": "先研究，再打磨每个细节。",
      "ds1.t": "研究", "ds1.p": "在设计之前，先看你所在领域最好的做法。",
      "ds2.t": "设计", "ds2.p": "每个页面、按钮和文字都有它的理由。",
      "ds3.t": "开发", "ds3.p": "快速、自适应，并在手机和电脑上逐一检查。",
      "ds4.t": "持续陪伴", "ds4.p": "上线之后，我们继续改进。",

      "l.title": "RASMY 实验室 · RASMY",
      "l.micro": "RASMY 实验室",
      "l.h1a": "我们打造", "l.h1b": "并拥有的产品。",
      "l.lead": "实验室是 RASMY 打造自有产品的地方。每个产品都源于我们近距离看到的真实需求。",
      "k.tag": "教会服务", "k.t": "Kenisty（我的教会）", "k.p": "以阿拉伯语为先的教会服务应用：考勤、探访、主日学课程和祈祷，在同工的手机上，离线也能用。", "k.go": "访问 Kenisty",
      "v.tag": "医疗", "v.t": "VELTRA", "v.p": "为诊所打造的安静的运营系统：预约、病历时间线、处方、化验和账单集于一处。分批向诊所开放。", "v.go": "访问 VELTRA",
      "ai.tag": "AI 影片", "ai.t": "AI 概念影片 001", "ai.p": "在真实制作中诚实地使用 AI：概念、画面与运动，最后由人工完成。", "ai.go": "在首页观看",
      "l.why.a": "我们为什么做产品，", "l.why.b": "让每个项目都积累下来。",
      "l.why.p": "客户项目支撑今天，产品建立长久的东西。每个项目的经验都会带进下一个。"
    }
  };

  var store = { get: function () { try { return localStorage.getItem("rasmy-lang"); } catch (e) { return null; } },
                set: function (v) { try { localStorage.setItem("rasmy-lang", v); } catch (e) {} } };
  var en = {};
  var nodes = document.querySelectorAll("[data-i18n]");
  for (var i = 0; i < nodes.length; i++) en[nodes[i].getAttribute("data-i18n")] = nodes[i].textContent;
  var titleKey = doc.getAttribute("data-title-key");
  var enTitle = document.title;

  function apply(lang) {
    if (lang !== "ar" && lang !== "zh") lang = "en";
    var dict = T[lang] || {};
    for (var i = 0; i < nodes.length; i++) {
      var k = nodes[i].getAttribute("data-i18n");
      nodes[i].textContent = lang === "en" ? en[k] : (dict[k] || en[k]);
    }
    document.title = lang === "en" || !titleKey ? enTitle : (dict[titleKey] || enTitle);
    doc.lang = lang;
    doc.dir = lang === "ar" ? "rtl" : "ltr";
    var btns = document.querySelectorAll("[data-lang]");
    for (var j = 0; j < btns.length; j++) btns[j].setAttribute("aria-pressed", String(btns[j].getAttribute("data-lang") === lang));
  }

  var q = new URLSearchParams(location.search).get("lang");
  apply(q || store.get() || "en");
  document.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("[data-lang]") : null;
    if (!b) return;
    var lang = b.getAttribute("data-lang");
    store.set(lang);
    apply(lang);
  });

  // reveal on scroll (works in every browser; CSS hides nothing without .js)
  var reveals = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) {
    for (var r = 0; r < reveals.length; r++) reveals[r].classList.add("in");
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    for (var r2 = 0; r2 < reveals.length; r2++) io.observe(reveals[r2]);
  }
})();
