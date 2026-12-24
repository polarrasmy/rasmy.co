// Review build. Only named catalogue entries may enter the draft from the URL.
(() => {
  // Film page slugs and headings [en, ar, zh]. Legacy pages use localised
  // catalogue titles where their own headings were English in every locale.
  const films = {
    "dar-global": ["TRUMP", "ترامب · دار جلوبال", "TRUMP · DAR Global"],
    "film-1215367938": ["Cherry in Marassi", "تشيري في مراسي", "Cherry 在马拉西"],
    "cherry-on-top": ["Cherry On Top", "تشيري أون توب · جناح مراسي", "Cherry On Top · 马拉西展馆"],
    "film-1151610689": ["Quanzhou · 630 Art Gathering", "لقاء الفنون في تشيوانتشو · 630", "630泉州笔会"],
    "film-1151609417": ["Quanzhou · June 21–22", "جولة في تشيوانتشو · ٢١ و٢٢ يونيو", "泉州之旅 · 6月21日至22日"],
    "quanzhou": ["Quanzhou", "جولة في تشيوانتشو · ١٩ و٢٠ يونيو", "泉州之旅 · 6月19日至20日"],
    "club-s": ["CLUB S", "كلوب إس · سوديك", "Club S · SODIC 埃及"],
    "rasha-pasha": ["Rasha Pasha", "أزياء رشا باشا", "Rasha Pasha 时装"],
    "film-1151604665": ["JUST FIN", "JUST FIN", "JUST FIN"],
    "film-1151521749": ["EDNC Christmas 2026", "كريسماس EDNC ٢٠٢٦", "EDNC 圣诞节 2026"],
    "golf": ["Golf 2025", "جولف ٢٠٢٥", "高尔夫 2025"],
    "haval-h6": ["HAVAL H6 HEV · 03", "HAVAL H6 HEV · 03", "哈弗 H6 HEV · 03"],
    "jolion": ["HAVAL Jolion Pro", "HAVAL Jolion Pro", "哈弗 Jolion Pro"],
    "film-1075675981": ["HAVAL H6 HEV · 02", "HAVAL H6 HEV · 02", "哈弗 H6 HEV · 02"],
    "film-1075675806": ["SODIC Sport Club · Champions", "أبطال نادي سوديك الرياضي", "SODIC 体育俱乐部 · 冠军"],
    "film-1072794742": ["HAVAL H6 · Interior", "HAVAL H6 · Interior", "哈弗 H6 · 内饰"],
    "film-1072790160": ["HAVAL H6 HEV · 01", "HAVAL H6 HEV · 01", "哈弗 H6 HEV · 01"],
    "film-1018918420": ["FeedMix · Behind the Scenes", "كواليس تصوير FeedMix", "FeedMix 幕后花絮"],
    "film-1001419772": ["8233 Kingsbrook Rd · Houston", "٨٢٣٣ كينجزبروك · هيوستن", "休斯敦 · Kingsbrook 路 8233 号"],
    "film-1000447041": ["Texas Real Estate", "عقارات تكساس", "得克萨斯州房产"],
    "film-950585731": ["Bea Chill · Child", "Bea Chill · الطفل", "Bea Chill · 孩子篇"],
    "film-950585365": ["Bea Chill · Casa Chill", "Bea Chill · كازا تشيل", "Bea Chill · Casa Chill"],
    "film-950584441": ["AATBANEG", "إعلان AATBANEG", "AATBANEG 广告"],
    "film-950578929": ["New Alamein Festival 2023", "مهرجان العلمين الجديدة ٢٠٢٣", "新阿拉曼节 2023"],
    "film-948775313": ["Optaline · 02", "أوبتالين · ٠٢", "Optaline · 02"],
    "film-943324010": ["El Kbous Tea · Mostafa Amar", "شاي الكبوس · مصطفى قمر", "El Kbous 茶 · Mostafa Amar"],
    "morshedy": ["Morshedy Group", "مجموعة المرشدي", "Morshedy 集团"],
    "film-937094550": ["GRO Milk · 02", "لبن GRO · ٠٢", "GRO 牛奶 · 02"],
    "film-937094458": ["GRO Milk · 01", "لبن GRO · ٠١", "GRO 牛奶 · 01"],
    "film-937093949": ["Bee Group", "بي جروب", "Bee Group"],
    "villa-kavali": ["Villa Kavali", "فيلا كافالي · دبي", "迪拜 · Kavali 别墅"],
    "shkoon": ["Shkoon Live", "حفلة شكون", "Shkoon 现场"],
    "film-870174227": ["Almas × Amadio · Aaksohom", "ألماس وأماديو · عكسهم", "Almas × Amadio · Aaksohom"],
    "film-869741265": ["Let’s Go to Siwa · 02", "يلا نروح سيوة · ٠٢", "去锡瓦吧 · 02"],
    "film-869741181": ["Siwa · Interview 02", "سيوة · لقاء ٠٢", "锡瓦访谈 · 02"],
    "film-869741068": ["Siwa · Interview 01", "سيوة · لقاء ٠١", "锡瓦访谈 · 01"],
    "film-869737636": ["Tac · Sahel 02", "Tac · الساحل ٠٢", "Tac · 北海岸 02"],
    "film-869737431": ["Tac · Sahel 01", "Tac · الساحل ٠١", "Tac · 北海岸 01"],
    "film-867611321": ["Orcas · 02", "أوركاس · ٠٢", "Orcas · 02"],
    "film-867610960": ["Orcas · 01", "أوركاس · ٠١", "Orcas · 01"],
    "film-867607070": ["Optaline · Interview 01", "أوبتالين · لقاء ٠١", "Optaline 访谈 · 01"],
    "film-867605126": ["Optaline · 01", "أوبتالين · ٠١", "Optaline · 01"],
    "film-867575168": ["Optaline · Interview 02", "أوبتالين · لقاء ٠٢", "Optaline 访谈 · 02"],
    "film-867574295": ["Let’s Go to Siwa · 01", "يلا نروح سيوة · ٠١", "去锡瓦吧 · 01"],
    "film-867458059": ["ROOM Art Space", "روم آرت سبيس", "ROOM 艺术空间"],
    "film-867457589": ["SHIFA Hospital · 02", "مستشفى شفا · ٠٢", "SHIFA 医院 · 02"],
    "film-867457306": ["SHIFA Hospital · 01", "مستشفى شفا · ٠١", "SHIFA 医院 · 01"],
    "film-867456981": ["A5rass · Harga’ak Ghareeb", "الأخرس · هرجعك غريب", "A5rass · Harga’ak Ghareeb"],
    "film-867456413": ["Sahel", "إعلان الساحل", "北海岸广告"]
  };

  function setup() {
    const f = document.getElementById('brief');
    if (!f) return;
    const field = key => f.elements.namedItem(key);
    const state = f.querySelector('#brief-state');
    const group = f.querySelector('fieldset');
    const lang = document.documentElement.lang || f.lang;
    const ar = /^ar(?:-|$)/i.test(lang);
    const zh = /^zh(?:-|$)/i.test(lang);
    const t = (en, eg, cn) => zh ? cn : ar ? eg : en;
    const value = name => field(name).value.trim();
    // The single type is retained for older portfolio URLs and studio.js.
    // The visible controls and the outgoing draft always use the full choice.
    const categories = field('type');
    const boxes = [...f.querySelectorAll('input[name="needs"]')];
    const aliases = { auto: 'film', place: 'film', services: 'film', ailab: 'labs' };
    const projects = {
      king: ['web', t('King Long website', 'موقع كينج لونج', '金龙客车网站')],
      haval: ['auto', t('HAVAL Jolion Pro', 'HAVAL Jolion Pro', '哈弗 Jolion Pro')],
      morshedy: ['place', t(...films.morshedy)],
      'unit-films': ['film', t('RASMY Films', 'رسمي فيلمز', 'RASMY 影业')],
      'unit-studio': ['social', t('RASMY Studio', 'استوديو رسمي', 'RASMY 创意工作室')],
      'unit-digital': ['web', t('RASMY Digital', 'رسمي ديجيتال', 'RASMY 数字体验')],
      'unit-labs': ['labs', t('RASMY Labs', 'معمل رسمي', 'RASMY 实验室')],
      'unit-products': ['product', t('RASMY Products', 'منتجات رسمي', 'RASMY 软件产品')]
    };
    const query = new URLSearchParams(location.search);
    function single(key) {
      const values = query.getAll(key);
      return values.length === 1 ? values[0] : '';
    }
    const known = (map, key) => Object.prototype.hasOwnProperty.call(map, key);
    const validType = type => [...categories.options].some(o => o.value === type);
    const service = type => known(aliases, type) ? aliases[type] : type;
    const ref = single('ref');
    const project = known(projects, ref) ? projects[ref] :
      known(films, ref) ? ['film', t(...films[ref])] : null;
    const referenceLines = [];
    if (project) {
      const label = ref.startsWith('unit-') ? t('Team', 'الفريق', '团队') :
        t('Project reference', 'مرجع المشروع', '参考项目');
      const row = document.createElement('p');
      row.className = 'brief-note brief-reference';
      const name = document.createElement('bdi');
      name.textContent = project[1];
      row.append(label + ' · ', name);
      group.insertBefore(row, group.querySelector('.brief-needs'));
      referenceLines.push(row.textContent);
    }

    const selected = () => boxes.filter(box => box.checked);
    function syncLocales() {
      const selectedKeys = selected().map(box => box.value);
      if (!selectedKeys.includes(service(categories.value))) {
        categories.value = selectedKeys[0] || 'other';
      }
      const params = new URLSearchParams();
      if (selectedKeys.length || project) params.set('type', categories.value);
      if (project) params.set('ref', ref);
      if (selectedKeys.length) params.set('needs', selectedKeys.join(','));
      document.querySelectorAll('[data-locale]').forEach(a => { a.search = params.toString(); });
    }
    const requested = single('type');
    categories.value = validType(requested) ? requested : project?.[0] || 'other';
    const initial = new Set(query.getAll('needs').flatMap(v=>v.split(',')).map(key => key.trim()));
    // Explicit choices override a default suggested by a film or team page.
    if (!boxes.some(box => initial.has(box.value))) initial.add(service(categories.value));
    boxes.forEach(box => {
      box.checked = initial.has(box.value);
      box.addEventListener('change', syncLocales);
    });
    const edit = f.querySelector('.brief-needs');
    const holder = document.createElement('details');
    holder.className = 'chosen-services';
    const summary = document.createElement('summary');
    const describe = () => {
      const labels = selected().map(box=>box.nextElementSibling.textContent);
      summary.textContent = labels.length ? labels.join(zh ? '、' : ar ? '، ' : ', ') : t('Services (optional)','الخدمات (اختياري)','选择服务（可选）');
    };
    holder.open = !selected().length && matchMedia('(min-width: 881px)').matches;
    edit.before(holder);
    holder.append(summary,edit);
    describe();
    edit.addEventListener('change',describe);
    function choose(type) {
      if (!validType(type)) return;
      categories.value = type;
      const box = boxes.find(item => item.value === service(type));
      if (box) box.checked = true;
      describe();
      syncLocales();
    }
    categories.addEventListener('change', () => choose(categories.value));
    document.querySelectorAll('[data-project]').forEach(link => {
      link.addEventListener('click', () => choose(link.dataset.project));
    });
    syncLocales();

    function show(message, focus = false) {
      state.textContent = message;
      if (focus) state.focus();
    }
    window.addEventListener('pageshow', () => {describe();syncLocales();});
    const subject = t('Project brief', 'طلب مشروع', '项目需求');
    function manualText() {
      const services = selected().map(box => box.nextElementSibling.textContent);
      const summary = services.length ? t('Services', 'الخدمات', '服务') + ' · ' +
        services.join(zh ? '、' : ar ? '، ' : ', ') : '';
      const subtype = known(aliases, categories.value) ? categories.selectedOptions[0].textContent : '';
      return [subject, ...referenceLines, summary, subtype, value('name'), value('company'),
        value('email'), value('location'), value('timeline'),
        value('details') && '\n' + value('details')].filter(Boolean).join('\n');
    }
    f.querySelectorAll('[data-send]').forEach(button => button.addEventListener('click', async () => {
      if (!value('details') && !selected().length && !project) {
        show(t('Describe the project or select a service.', 'اكتب سطر عن مشروعك أو اختار خدمة.', '请简单描述需求或选择服务。'));
        field('details').focus();
        return;
      }
      if (value('email') && !field('email').validity.valid) {
        field('email').closest('details').open = true;
        field('email').reportValidity();
        return;
      }
      const note = manualText();
      if (button.dataset.send === 'copy') {
        try {
          await navigator.clipboard.writeText(note);
          show(t('Brief copied. Send it to pola@rasmy.co.', 'نسخنا تفاصيل الطلب. ابعتها على pola@rasmy.co.', '已复制需求，请发送至 pola@rasmy.co。'));
        } catch {
          let draft = f.querySelector('#brief-copy');
          if(!draft){draft = document.createElement('textarea');draft.id='brief-copy';draft.dir='auto';draft.readOnly=true;draft.rows=8;draft.setAttribute('aria-label',subject);state.before(draft)}
          draft.value=note; draft.focus(); draft.select();
          show(t('Select your text and copy it manually.', 'حدّد تفاصيل طلبك وانسخها يدويًا.', '请选中项目需求并手动复制。'));
        }
        return;
      }
      const line = [subject, ...selected().map(box=>box.nextElementSibling.textContent)].join(' · ');
      const prefix = 'mailto:pola@rasmy.co?subject=' + encodeURIComponent(line) + '&body=';
      const url = prefix + encodeURIComponent(note);
      if (url.length > 1900) return show(t(
        'This brief is long. Copy the text, then paste it in your email.',
        'الطلب طويل. استخدم زر نسخ التفاصيل والصقها في البريد الإلكتروني.', '项目需求较长，请复制后粘贴到电子邮件 中。'), true);
      show(t('Review your message in the app and press send there.', 'راجع الرسالة في التطبيق واضغط إرسال من هناك.', '请在相应应用中核对消息并点击发送。'));
      window.location.href = url;
    }));

    // In this preview there is no intake endpoint or storage consent.
    f.addEventListener('submit', event => {
      event.preventDefault();
      show(t('Review your draft in email. Nothing has been sent.',
        'راجع مسودة الرسالة في البريد. مفيش بيانات اتبعتت.', '请在邮件 中核对草稿。尚未发送任何数据。'), true);
    });
    group.disabled = false;
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setup, {once:true});
  else setup();
})();

