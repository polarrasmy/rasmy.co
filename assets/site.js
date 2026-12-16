// RASMY inner pages: language switch (English, Arabic, Chinese), scroll reveals.
// English lives in the HTML itself, so the pages read fully without JavaScript.
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");

  var T = {
 "ar": {
  "skip": "انتقل إلى المحتوى",
  "nav.services": "الخدمات",
  "nav.work": "الأعمال",
  "nav.digital": "ديجيتال",
  "nav.labs": "لابس",
  "nav.about": "من نحن",
  "nav.cta": "احجز موعد تصوير",
  "footer.line": "رسمي · إنتاج أفلام وحلول رقمية، القاهرة × الصين",
  "band.t1": "لديك فكرة لفيلم؟",
  "band.t2": "لنبدأ التخطيط.",
  "band.lead": "سبعة أسئلة قصيرة تأخذ دقيقة، ويردّ عليك بولا بنفسه.",
  "band.cta": "احجز موعد تصوير",
  "go.work": "شاهد كل الأعمال",
  "go.watch": "شاهد الفيلم",
  "s.title": "الخدمات · رسمي",
  "s.micro": "الخدمات",
  "s.h1a": "إنتاج أفلام،",
  "s.h1b": "حيثما تكون القصة.",
  "s.lead": "نخطّط للفيلم ونصوّره ونسلّمه جاهزًا، من الفكرة الأولى حتى النسخة النهائية. وفيما يلي أماكن تدور فيها أفلامنا.",
  "s.where.a": "أماكن تدور فيها أفلامنا،",
  "s.where.b": "والأفلام هي الدليل.",
  "s.where.p": "وراء كل مكان هنا فيلم مكتمل يمكنك مشاهدته.",
  "pl.eg.tag": "مصر",
  "pl.eg.t": "مجموعة المرشدي",
  "pl.eg.p": "تصوير معماري ليلي لشركة تطوير عقاري مصرية، إلى جانب فيلم نادي سوديك وأفلام هافال في الاستوديو.",
  "pl.sa.tag": "السعودية · الدرعية",
  "pl.sa.t": "فيلم تراثي لدار جلوبال",
  "pl.sa.p": "فيلم يبني عالم العلامة على تراث الدرعية.",
  "pl.ae.tag": "الإمارات · دبي",
  "pl.ae.t": "فيلا كافالي",
  "pl.ae.p": "فيلم لمسكن فاخر بنسخة مخصّصة للسوشيال ميديا.",
  "pl.cn.tag": "الصين · تشيوانتشو",
  "pl.cn.t": "تشيوانتشو",
  "pl.cn.p": "فيلم سياحي عن ثقافة المدينة الحيّة.",
  "pl.tv.tag": "فيلم سينمائي · Apple TV+",
  "pl.tv.t": "Fountain of Youth",
  "pl.tv.p": "ضمن فريق الكاميرا في فيلم جاي ريتشي الأصلي لعام 2025.",
  "pl.tv.go": "عرض المشاركة",
  "pl.next.t": "مكانك هو التالي.",
  "pl.next.p": "أخبرنا بالمكان والموعد، ونخطّط للتصوير على أساسهما.",
  "s.make.a": "ما نصنعه،",
  "s.make.b": "من تصوير حقيقي.",
  "mk.auto.t": "أفلام السيارات",
  "mk.auto.p": "تفاصيل المنتج والحركة وأفلام الإطلاق لسيارتي هافال H6 وجوليون برو.",
  "mk.re.t": "العقارات والضيافة",
  "mk.re.p": "فيلما ترامب وفندي لدار جلوبال، وفيلا كافالي في دبي.",
  "mk.dest.t": "السياحة والثقافة",
  "mk.dest.p": "مدن وناسها على الشاشة، من تشيوانتشو إلى القاهرة.",
  "mk.brand.t": "العلامات التجارية والحفلات",
  "mk.brand.p": "أفلام للعلامات التجارية وتصوير للحفلات، من مجموعة المرشدي إلى حفل شكون.",
  "s.how.a": "كيف يُصنع الفيلم،",
  "s.how.b": "في أربع خطوات واضحة.",
  "st1.t": "الفكرة والنطاق",
  "st1.p": "الهدف والجمهور والسوق والموعد وحدود الميزانية.",
  "st2.t": "المعالجة والخطة",
  "st2.p": "الاتجاه الإبداعي والمراجع والنطاق وخطة الإنتاج.",
  "st3.t": "الفريق والتصوير",
  "st3.p": "اختيار الممثلين والأماكن والترتيبات ويوم التصوير.",
  "st4.t": "المونتاج والتسليم",
  "st4.p": "المونتاج وتصحيح الألوان والصوت والنسخ النهائية.",
  "d.title": "رسمي ديجيتال · رسمي",
  "d.micro": "رسمي ديجيتال",
  "d.h1a": "مواقع وأنظمة،",
  "d.h1b": "بعين صانع أفلام.",
  "d.lead": "يصمّم رسمي ديجيتال المواقع والأدوات والأنظمة الآلية ويبنيها، للعلامات التي تهتم بصورتها.",
  "d.what.a": "ما نبنيه،",
  "d.what.b": "ثلاثة أنواع من العمل.",
  "web.t": "المواقع",
  "web.p": "مواقع سريعة وواضحة تعرض المنتج جيدًا على كل شاشة. موقع كينج لونج مصر من تنفيذنا.",
  "web.go": "زيارة موقع كينج لونج مصر",
  "auto.t": "الأنظمة الآلية",
  "auto.p": "قوائم العملاء والتقارير والفواتير والمتابعات تعمل وحدها، دون أن يلاحقها أحد.",
  "prod.t": "منتجاتنا",
  "prod.p": "نبني منتجاتنا الخاصة أيضًا، مثل كنيستي وفلترا. هذا هو رسمي لابس.",
  "prod.go": "اكتشف لابس",
  "d.how.a": "طريقتنا في العمل،",
  "d.how.b": "البحث أولًا، ثم كل التفاصيل.",
  "ds1.t": "البحث",
  "ds1.p": "ما يفعله الأفضل في مجالك، قبل أن نصمّم أي شيء.",
  "ds2.t": "التصميم",
  "ds2.p": "كل شاشة وزر وكلمة في مكانها لسبب.",
  "ds3.t": "التنفيذ",
  "ds3.p": "سريع ومتجاوب، ونختبره على الموبايل واللابتوب.",
  "ds4.t": "نبقى معك",
  "ds4.p": "نواصل تطويره بعد الإطلاق.",
  "l.title": "رسمي لابس · رسمي",
  "l.micro": "رسمي لابس",
  "l.h1a": "منتجات نبنيها",
  "l.h1b": "ونملكها.",
  "l.lead": "لابس هو المكان الذي يبني فيه رسمي منتجاته الخاصة، وكل منتج يبدأ من احتياج حقيقي رأيناه عن قرب.",
  "k.tag": "خدمة الكنيسة",
  "k.t": "كنيستي",
  "k.p": "تطبيق عربي لخدمة الكنيسة: الحضور والافتقاد ومدارس الأحد والصلوات، على موبايل الخادم، حتى دون إنترنت.",
  "k.go": "زيارة كنيستي",
  "v.tag": "الرعاية الصحية",
  "v.t": "فلترا",
  "v.p": "نظام هادئ لإدارة العيادات: المواعيد وملف المريض والروشتات والتحاليل والفواتير في مكان واحد. نفتحه للعيادات على دفعات.",
  "ai.tag": "فيلم بالذكاء الاصطناعي",
  "ai.t": "فيلم تجريبي 001",
  "ai.p": "استخدام معلن للذكاء الاصطناعي داخل إنتاج حقيقي: الفكرة والشكل والحركة، والتشطيب يدوي.",
  "ai.go": "شاهده في الصفحة الرئيسية",
  "l.why.a": "لماذا نبني منتجات؟",
  "l.why.b": "ليضيف كل مشروع للذي يليه.",
  "l.why.p": "عمل العملاء يغطي اليوم، والمنتجات تبني ما يدوم. وكل درس من مشروع ينتقل إلى المشروع التالي."
 },
 "zh": {
  "skip": "跳到正文",
  "nav.services": "服务",
  "nav.work": "作品",
  "nav.digital": "数字服务",
  "nav.labs": "实验室",
  "nav.about": "关于我们",
  "nav.cta": "预约拍摄",
  "footer.line": "RASMY · 影视制作与数字服务，开罗 × 中国",
  "band.t1": "心里有一部影片？",
  "band.t2": "我们一起规划。",
  "band.lead": "七个简短问题，大约一分钟，Pola 会亲自回复你。",
  "band.cta": "预约拍摄",
  "go.work": "查看全部作品",
  "go.watch": "观看影片",
  "s.title": "服务 · RASMY",
  "s.micro": "服务",
  "s.h1a": "影视制作，",
  "s.h1b": "故事在哪里，我们就去哪里。",
  "s.lead": "RASMY 为品牌策划、拍摄并完成影片，从最初的创意到最终成片。下面是我们影片里的地方。",
  "s.where.a": "我们影片里的地方，",
  "s.where.b": "成片就是证明。",
  "s.where.p": "下面每个地点，都有一部可以观看的完整影片。",
  "pl.eg.tag": "埃及",
  "pl.eg.t": "Morshedy 集团",
  "pl.eg.p": "为埃及地产开发商拍摄的夜景建筑影片，另有 SODIC 的 CLUB S 和哈弗棚拍影片。",
  "pl.sa.tag": "沙特阿拉伯 · 德拉伊耶",
  "pl.sa.t": "DAR Global 文化遗产影片",
  "pl.sa.p": "以德拉伊耶的历史文化为根基的品牌影片。",
  "pl.ae.tag": "阿联酋 · 迪拜",
  "pl.ae.t": "Villa Kavali 别墅",
  "pl.ae.p": "为社交媒体剪辑的豪宅影片。",
  "pl.cn.tag": "中国 · 泉州",
  "pl.cn.t": "泉州",
  "pl.cn.p": "一部关于这座城市鲜活文化的目的地影片。",
  "pl.tv.tag": "院线电影 · Apple TV+",
  "pl.tv.t": "《青春之泉》",
  "pl.tv.p": "参与盖·里奇 2025 年 Apple 原创电影的摄影部门工作。",
  "pl.tv.go": "查看署名",
  "pl.next.t": "下一站，你的地方。",
  "pl.next.p": "告诉我们地点和时间，我们围绕它来安排拍摄。",
  "s.make.a": "我们拍什么，",
  "s.make.b": "全部来自真实拍摄。",
  "mk.auto.t": "汽车影片",
  "mk.auto.p": "为哈弗 H6 HEV 与哈弗初恋拍摄的产品细节与上市影片。",
  "mk.re.t": "地产与酒店",
  "mk.re.p": "为 DAR Global 拍摄的 TRUMP 与 Fendi 影片，以及迪拜的 Villa Kavali。",
  "mk.dest.t": "目的地与文化",
  "mk.dest.p": "把城市和人带上银幕，从泉州到开罗。",
  "mk.brand.t": "品牌与现场活动",
  "mk.brand.p": "品牌影片与现场演出，从 Morshedy 集团到 Shkoon 音乐会。",
  "s.how.a": "一部影片的诞生，",
  "s.how.b": "四个清晰的步骤。",
  "st1.t": "需求与范围",
  "st1.p": "目标、受众、市场、时间和预算区间。",
  "st2.t": "创意方案与计划",
  "st2.p": "创意方向、参考、范围和制作计划。",
  "st3.t": "团队与拍摄",
  "st3.p": "选角、场地、后勤与正式拍摄。",
  "st4.t": "后期与交付",
  "st4.p": "剪辑、调色、声音、多版本与最终成片。",
  "d.title": "RASMY 数字服务 · RASMY",
  "d.micro": "RASMY 数字服务",
  "d.h1a": "网站与系统，",
  "d.h1b": "用电影人的眼光打造。",
  "d.lead": "RASMY 数字服务为重视品牌形象的企业设计并开发网站、工具和自动化流程。",
  "d.what.a": "我们做什么，",
  "d.what.b": "三类工作。",
  "web.t": "网站",
  "web.p": "快速、清晰，在每块屏幕上都能把产品讲清楚。金龙客车埃及官网就是我们做的。",
  "web.go": "访问金龙客车埃及官网",
  "auto.t": "自动化",
  "auto.p": "客户名单、报表、发票和跟进自动运行，无需专人盯着。",
  "prod.t": "自有产品",
  "prod.p": "我们也开发自己的产品，例如 Kenisty 和 VELTRA，这就是 RASMY 实验室。",
  "prod.go": "了解实验室",
  "d.how.a": "我们的做法，",
  "d.how.b": "先研究，再打磨每个细节。",
  "ds1.t": "调研",
  "ds1.p": "设计之前，先研究你所在行业最好的做法。",
  "ds2.t": "设计",
  "ds2.p": "每个页面、按钮和文字都有它的理由。",
  "ds3.t": "开发",
  "ds3.p": "快速、自适应，在手机和电脑上逐一测试。",
  "ds4.t": "持续优化",
  "ds4.p": "上线后持续改进。",
  "l.title": "RASMY 实验室 · RASMY",
  "l.micro": "RASMY 实验室",
  "l.h1a": "我们自己打造",
  "l.h1b": "并拥有的产品。",
  "l.lead": "实验室是 RASMY 打造自有产品的地方，每个产品都源于我们亲眼见到的真实需求。",
  "k.tag": "教会服务",
  "k.t": "Kenisty",
  "k.p": "以阿拉伯语为主的教会服务应用：签到、关怀跟进、主日学和祷告，装在同工的手机里，没有网络也能用。",
  "k.go": "访问 Kenisty",
  "v.tag": "医疗",
  "v.t": "VELTRA",
  "v.p": "为诊所打造的从容系统：预约、病历时间线、处方、检验和收费集于一处。正分批向诊所开放。",
  "ai.tag": "AI 影片",
  "ai.t": "AI 概念影片 001",
  "ai.p": "在真实制作中公开使用 AI：概念、画面与运动，最后由人工完成。",
  "ai.go": "在首页观看",
  "l.why.a": "为什么做产品，",
  "l.why.b": "让每个项目都有积累。",
  "l.why.p": "客户项目支撑当下，产品沉淀长久。每个项目的经验都会带进下一个。"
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
    var opts = document.querySelectorAll("[data-lang]");
    for (var j = 0; j < opts.length; j++) opts[j].setAttribute("aria-checked", String(opts[j].getAttribute("data-lang") === lang));
    var now = document.querySelector(".lang-now");
    if (now) now.textContent = { en: "EN", ar: "ع", zh: "中" }[lang];
    var lb = document.querySelector(".lang-btn");
    if (lb) lb.setAttribute("aria-label", { en: "Language", ar: "اللغة", zh: "语言" }[lang]);
  }

  // English unless the visitor picked a language here before (or ?lang= in the link)
  var q = new URLSearchParams(location.search).get("lang");
  apply(q || store.get() || "en");

  // one language button that opens a small menu
  var btn = document.querySelector(".lang-btn"), menu = document.querySelector(".lang-menu");
  function setOpen(open) {
    if (!btn || !menu) return;
    btn.setAttribute("aria-expanded", String(open));
    if (open) { menu.hidden = false; requestAnimationFrame(function () { menu.classList.add("open"); }); }
    else { menu.classList.remove("open"); setTimeout(function () { if (!menu.classList.contains("open")) menu.hidden = true; }, 260); }
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target : null;
    if (!t) return;
    if (t.closest(".lang-btn")) { setOpen(btn.getAttribute("aria-expanded") !== "true"); return; }
    var o = t.closest("[data-lang]");
    if (o) { var lang = o.getAttribute("data-lang"); store.set(lang); apply(lang); setOpen(false); btn.focus(); return; }
    if (!t.closest(".lang-menu")) setOpen(false);
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && btn && btn.getAttribute("aria-expanded") === "true") { setOpen(false); btn.focus(); } });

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
