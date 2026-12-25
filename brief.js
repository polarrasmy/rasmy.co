// Only the allowlisted project category may be prefilled. No storage or automatic sends.
(() => {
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
    const label = name => field(name).selectedOptions[0].textContent;
    const types = new Set(['film','auto','place','services','social','ailab','other']);
    let attempt, busy = false, started = performance.now();

    function show(message, focus = false) {
      state.textContent = message;
      if (focus) state.focus();
    }
    function report(key, message) {
      const input = field(key);
      show(message);
      input.setAttribute('aria-invalid', 'true');
      input.setCustomValidity(message);
      input.focus();
      input.reportValidity();
      input.setCustomValidity('');
      input.addEventListener('input', () => {
        input.removeAttribute('aria-invalid');
        if (state.textContent === message) show('');
      }, {once:true});
    }
    function normalPhone(text) {
      // Preserve the visible input. Accept pasted international and Arabic digits.
      const number = text.normalize('NFKC')
        .replace(/[٠-٩۰-۹]/g, digit => String(digit.charCodeAt(0) & 15))
        .replace(/[\s().\-\u2010-\u2015\u061c\u200e\u200f]/g, '')
        .replace(/^00(?=[1-9][0-9]{6,14}$)/, '+')
        .replace(/^(\+20)0(?=1[0125][0-9]{8}$)/, '$1');
      return /^\+?[0-9]{7,15}$/.test(number) ? number : '';
    }
    function choose(type) {
      if (!busy && types.has(type)) field('type').value = type;
    }
    const requested = new URLSearchParams(location.search).getAll('type');
    if (requested.length === 1) choose(requested[0]);
    document.querySelectorAll('[data-project]').forEach(link => {
      link.addEventListener('click', () => choose(link.dataset.project));
    });

    // A film page or a fee can name itself (?ref=fendi). Only names printed in this page are accepted, never free text.
    let refLine = '';
    try {
      const refs = JSON.parse(document.getElementById('brief-refs').textContent);
      const ref = new URLSearchParams(location.search).get('ref');
      if (Object.hasOwn(refs, ref) && !value('details')) {
        refLine = refs[ref];
        field('details').value = refLine + '\n';
      }
    } catch {}
    const subject = t('Production brief', 'طلب إنتاج', '项目制作需求');
    function manualText() {
      const phone = normalPhone(value('phone')) || value('phone');
      return [subject, value('name'), value('company'), value('email'), phone,
        label('type'), label('budget') + (ar && value('budget') !== 'unsure' ? ' دولار أمريكي' : ''),
        value('location'), value('timeline'), '\n' + value('details')].filter(Boolean).join('\n');
    }
    f.querySelectorAll('[data-send]').forEach(button => button.addEventListener('click', async () => {
      if (busy) return;
      const note = manualText();
      if (button.dataset.send === 'copy') {
        try {
          await navigator.clipboard.writeText(note);
          show(t('Brief copied. Paste it in a message to send.', 'نسخنا تفاصيل الطلب. الصقها في رسالة وابعتها.', '已复制项目需求。请粘贴到消息中发送。'));
        } catch {
          show(t('Select your text and copy it manually.', 'حدّد تفاصيل طلبك وانسخها يدويًا.', '请选中项目需求并手动复制。'));
        }
        return;
      }
      const wa = button.dataset.send === 'whatsapp';
      const prefix = wa ? 'https://wa.me/201222207815?text=' :
        'mailto:pola@rasmy.co?subject=' + encodeURIComponent(subject) + '&body=';
      const url = prefix + encodeURIComponent(note);
      if (url.length > 1900) return show(t(
        'This brief is long. Copy the text, then paste it in your email or WhatsApp.',
        'الطلب طويل. استخدم زر نسخ التفاصيل والصقها في البريد الإلكتروني أو واتساب.', '项目需求较长，请复制后粘贴到电子邮件或 WhatsApp 中。'), true);
      show(t('Review your message in the app and press send there.', 'راجع الرسالة في التطبيق واضغط إرسال من هناك.', '请在相应应用中核对消息并点击发送。'));
      if (wa) window.open(url, '_blank', 'noopener,noreferrer');
      else window.location.href = url;
    }));

    f.addEventListener('submit', async event => {
      event.preventDefault();
      if (busy) return;
      if (!value('name')) return report('name', t('Enter your name.', 'اكتب اسمك.', '请输入您的姓名。'));
      if (!value('details') || value('details') === refLine) return report('details', t('Describe the project.', 'اكتب تفاصيل المشروع.', '请介绍您的项目需求。'));
      const email = value('email');
      const phone = normalPhone(value('phone'));
      if (!email && !value('phone')) return report('email', t('Add your email or phone number.', 'اكتب بريدك الإلكتروني أو رقم تليفونك.', '请填写电子邮箱或电话号码。'));
      if (email && (field('email').validity.typeMismatch || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)))
        return report('email', t('Check your email address.', 'راجع عنوان البريد الإلكتروني.', '请检查电子邮箱地址。'));
      if (value('phone') && !phone) return report('phone', t(
        'Enter the phone number with a country code, for example +20 or +86.',
        'اكتب رقم التليفون بكود البلد، مثل ‎+20‎ لمصر أو ‎+86‎ للصين.', '请输入 7 至 15 位电话号码，建议添加国家区号，如 +86 或 +20。'));
      for (const key of ['name','company']) {
        if (/^[=+@-]/.test(value(key))) return report(key, t('Start with a name or a letter.', 'ابدأ الاسم بحرف.', '请勿以特殊符号开头。'));
      }
      if (!field('consent').checked) return report('consent', t(
        'Please agree to storage and follow-up to send the brief.',
        'لازم توافق على حفظ الطلب والتواصل بخصوصه عشان تقدر تبعته.', '提交前，请同意我们保存信息并就本项目与您联系。'));
      if (!['https://rasmy.co','https://www.rasmy.co'].includes(location.origin) || !window.crypto?.randomUUID)
        return show(t('Direct submission is unavailable in this preview or browser. No data was sent.',
          'الإرسال المباشر مش متاح في المعاينة دي أو من المتصفح ده. مفيش بيانات اتبعتت.', '当前预览页面或浏览器无法直接提交。尚未发送任何数据。'), true);
      const data = Object.fromEntries(new FormData(f));
      data.consent = field('consent').checked;
      data.phone = phone;
      const key = JSON.stringify(data);
      if (attempt?.key !== key) attempt = {id: crypto.randomUUID(), key};

      busy = true;
      group.disabled = true;
      show(t('Sending your brief…', 'جاري إرسال الطلب…', '正在提交项目需求…'));
      const controller = new AbortController();
      let timer;
      try {
        const delay = 2600 - (performance.now() - started);
        if (delay > 0 && delay <= 2600) await new Promise(done => setTimeout(done, delay));
        const body = JSON.stringify({...data, id: attempt.id, durationMs: Math.round(performance.now() - started)});
        timer = setTimeout(() => controller.abort(), 12000);
        const response = await fetch('https://pola-j.vercel.app/api/intake/brief/v2', {
          method:'POST', credentials:'omit', redirect:'error', referrerPolicy:'no-referrer',
          headers:{'Content-Type':'application/json'}, body, signal:controller.signal
        });
        if (response.status === 429) return show(t('Too many attempts. Please try again later or use email.',
          'عدد المحاولات كبير. حاول تاني بعد شوية أو ابعت لنا على البريد الإلكتروني.', '尝试次数过多，请稍后重试或改用电子邮件。'), true);
        if (response.status === 400) {
          started = performance.now();
          return show(t('Check your details and try again. You can also use email.',
            'راجع البيانات وحاول تاني. ممكن كمان تبعت لنا بالبريد الإلكتروني.', '请检查所填信息后重试，也可以通过电子邮件联系我们。'), true);
        }
        const receipt = await response.json();
        if (![200,201].includes(response.status) || receipt?.ok !== true ||
            typeof receipt.reference !== 'string' || !/^RB-[0-9A-F]{16}$/.test(receipt.reference)) throw Error();
        f.reset();
        attempt = undefined;
        started = performance.now();
        show(t('Brief received. Save your reference ' + receipt.reference + '. We will use your contact details to follow up.',
          'وصلنا طلبك. احتفظ بالرقم المرجعي \u2066' + receipt.reference + '\u2069. هنتواصل معاك بخصوص المشروع.', '已收到您的项目需求。请保存编号 ' + receipt.reference + '，我们会与您联系。'), true);
      } catch {
        show(t('We could not confirm receipt. Retry with the same details or copy your brief and email us.',
          'مقدرناش نتأكد إن الطلب وصل. جرّب تاني بنفس البيانات أو انسخ التفاصيل وابعتها بالبريد الإلكتروني.', '暂时无法确认是否收到您的需求。请保留原有信息重试，或复制内容后通过电子邮件发送给我们。'), true);
      } finally {
        clearTimeout(timer);
        busy = false;
        group.disabled = false;
      }
    });
    group.disabled = false;
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setup, {once:true});
  else setup();
})();
