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
      king: ['web', t('King Long website', 'موقع King Long', '金龙客车网站')],
      haval: ['auto', t('HAVAL Jolion Pro', 'HAVAL Jolion Pro', '哈弗 Jolion Pro')],
      morshedy: ['film', t('Morshedy Live','حفلة المرشدي','Morshedy 现场')],
      veltra: ['product', 'VELTRA'],
      kenisty: ['product', 'Kenisty'],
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
    const ticket=window.RasmyTicket;
    const store=ticket.storage;
    const draft=store('brief')||{};
    const inputs=['details','name','company','email','location','timeline'];
    function fill(saved){
      for(const key of inputs)field(key).value=typeof saved[key]==='string'?saved[key].slice(0,field(key).maxLength):'';
      if(inputs.slice(1).some(value))f.querySelector('.brief-more').open=true;
    }
    fill(draft);
    const moment=single('moment');
    const frame=(ref==='haval'||ref==='morshedy') && moment.startsWith(ref+'-') && ticket.get(moment);
    const referenceLines = [];
    if (project) {
      const label = ref.startsWith('unit-') ? t('Team', 'الفريق', '团队') :
        t('Project reference', 'مرجع المشروع', '参考项目');
      const row = document.createElement('p');
      row.className = 'brief-note brief-reference';
      const name = document.createElement('bdi');
      name.textContent = frame?frame.line:project[1];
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
      if(frame) params.set('moment',moment);
      if(single('ticket')==='1')params.set('ticket','1');
      if (selectedKeys.length) params.set('needs', selectedKeys.join(','));
      document.querySelectorAll('[data-locale]').forEach(a => { a.search = params.toString(); });
    }
    const requested = single('type');
    categories.value = validType(requested) ? requested : project?.[0] || 'other';
    const initial = new Set(query.getAll('needs').flatMap(v=>v.split(',')).map(key => key.trim()));
    if(!requested&&!query.has('needs')&&!project&&Array.isArray(draft.needs))draft.needs.forEach(key=>initial.add(key));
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
    holder.open = ref==='unit-digital' || (!selected().length && matchMedia('(min-width: 881px)').matches);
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
    const subject=t('Creative brief','ملخّص المشروع','项目需求');
    const add=(tag,cl,text)=>{
      const el=document.createElement(tag);el.className=cl;
      el.textContent=text||'';
      if(tag==='button')el.type='button';
      return el;
    };
    const extras=f.querySelector('.brief-more');
    const buttons=f.querySelector('.alternatives');
    const mail=buttons.querySelector('[data-send=email]');
    const saved=add('details','enquiry-refs');
    const count=add('summary','');
    const references=add('div','ticket-list');
    saved.append(count,references);
    holder.before(saved);
    const sheet=add('details','enquiry-summary');
    const preview=add('pre','brief-output');preview.dir='auto';
    const download=add('button','text-action',t('Save as text','حمّل ملف نصّي','下载文本'));
    const clear=add('button','text-action',t('Clear draft','امسح المسودة','清除草稿'));
    sheet.append(add('summary','',t('Review creative brief','راجع ملخّص المشروع','查看项目需求')),preview,download,clear);
    buttons.before(sheet);
    const status=add('p','draft-notice');
    buttons.after(status);
    function snapshot(){
      const data=Object.fromEntries(inputs.map(key=>[key,field(key).value]));
      data.needs=selected().map(item=>item.value);
      return data;
    }
    const services=()=>selected().map(box=>box.nextElementSibling.textContent);
    function projectText(){
      const labels=services();
      const serviceLine=labels.length?t('Services','الخدمات','服务')+' · '+labels.join(zh?'、':ar?'، ':', '):'';
      const refs=ticket.picks().filter(item=>item!==frame).map(({line})=>'• '+line);
      const order=[serviceLine,...referenceLines];
      if(refs.length)order.push(t('My ticket','تذكرتي','我的票根')+'\n'+refs.join('\n'));
      return [value('details'),...order].filter(Boolean).join('\n\n');
    }
    function manualText(){
      return [subject,projectText(),[value('name'),value('company'),value('email')].filter(Boolean).join(' · '),
        value('location')&&t('Market','السوق','市场')+' · '+value('location'),
        value('timeline')&&t('Timeline','التوقيت','时间')+' · '+value('timeline')].filter(Boolean).join('\n\n');
    }
    const fresh=()=>{preview.textContent=manualText()};
    function reflect(){
      const picks=ticket.picks();
      saved.hidden=!picks.length;
      count.textContent=t('My ticket','تذكرتي','我的票根')+' · '+picks.length;
      ticket.renderList(references);
      const picture=document.querySelector('.contactgrid .return-shot');
      if(picture){
        if(!picture.dataset.default)picture.dataset.default=picture.src;
        const focus=frame||picks.at(-1);
        picture.src=focus?.src||picture.dataset.default;
        picture.onerror=()=>{picture.onerror=null;picture.src=picture.dataset.default};
      }
      fresh();
    }
    saved.open=single('ticket')==='1'||ticket.picks().length<=2;
    document.addEventListener('rasmy:ticket',reflect);
    reflect();
    let accepted=false;
    function save(){
      if(accepted)return;
      const ok=store('brief',snapshot());
      status.textContent=ok?t('Draft saved in this tab.','المسودة محفوظة في التبويب ده.','草稿已保存在当前标签页。'):
        t('Storage is disabled. Download before leaving.','التخزين مقفول. حمّل الملخص قبل ما تخرج.','存储已停用，请在离开前下载。');
      fresh();
    }
    if(draft.details && (requested||query.has('needs')))save();
    f.addEventListener('input',save);
    f.addEventListener('change',save);
    document.querySelectorAll('[data-locale]').forEach(a=>a.addEventListener('click',save,{capture:true}));
    window.addEventListener('pageshow',e=>{
      if(e.persisted&&!accepted){
        const recent=store('brief');
        if(recent!==false)fill(recent||{});
      }
      describe();syncLocales();reflect();
    });
    const started=performance.now();
    const production=['https://rasmy.co','https://www.rasmy.co'].includes(location.origin);
    const trial=location.origin==='https://preview.rasmy.co';
    let consent,submit;
    function reset(){
      store('brief',null);store('attempt',null);fill({});
      if(consent)consent.checked=false;
      boxes.forEach(box=>box.checked=false);
      describe();syncLocales();fresh();show('');status.textContent='';
      f.querySelector('#brief-copy')?.remove();
    }
    clear.onclick=()=>{
      if(confirm(t('Clear your draft? Your ticket will stay.','تمسح المسودة وتحتفظ بالتذكرة؟','清除草稿并保留票根？')))reset();
    };
    function file(data,type,name){
      const url=URL.createObjectURL(new Blob([data],{type}));
      const a=add('a','');a.href=url;a.download=name;document.body.append(a);
      a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),45000);
    }
    download.onclick=()=>file('\uFEFF'+manualText(),'text/plain;charset=utf-8','RASMY-Brief.txt');
    const base64=s=>btoa(Array.from(new TextEncoder().encode(s),v=>String.fromCharCode(v)).join(''));
    function eml(){
      const data=['X-Unsent: 1','To: pola@rasmy.co','Subject: =?UTF-8?B?'+base64(subject)+'?=','MIME-Version: 1.0',
      'Content-Type: text/plain; charset=utf-8','Content-Transfer-Encoding: base64','',base64(manualText().replace(/\n/g,'\r\n')).match(/.{1,76}/g).join('\r\n'),''].join('\r\n');
      file(data,'message/rfc822','RASMY-Brief.eml');
      show(t('Email draft saved. Open it in a compatible mail app, review and send.','حمّلنا مسودة بريد. افتحها في تطبيق بريد بيدعم ملف EML، وراجعها وابعتها.','邮件草稿已下载。在支持 EML 的邮件应用中打开，检查后发送。'));
    }
    const mailfile=add('button','text-action',t('Email file (.eml)','مسودة بريد (.eml)','邮件文件 (.eml)'));
    mailfile.onclick=eml;sheet.insertBefore(mailfile,clear);
    function valid(direct=false){
      if(!projectText()){
        show(t('Describe your project or choose a service.','اكتب عن مشروعك أو اختار خدمة.','请描述项目或选择服务。'));
        field('details').focus();return false;
      }
      if(direct){
        for(const key of ['name','email']){
          if(!value(key)){
            extras.open=true;field(key).focus();
            show(t('Enter your name and email so we can reply.','اكتب اسمك وبريدك عشان نقدر نرد عليك.','请填写姓名和邮箱，方便我们回复。'));return false;
          }
        }
        for(const key of ['name','company'])if(/^[=+@-]/.test(value(key))){
          extras.open=true;field(key).focus();show(t('Start the name with a letter.','ابدأ الاسم بحرف.','请使用文字作为姓名或公司名的开头。'));return false;
        }
      }
      if(value('email')&&!field('email').validity.valid){
        extras.open=true;field('email').reportValidity();return false;
      }
      return true;
    }
    buttons.querySelector('[data-send=copy]').onclick=async()=>{
      if(!valid())return;
      try{
        await navigator.clipboard.writeText(manualText());
        show(t('Copied. Email your brief to pola@rasmy.co.','نسخنا الطلب. ابعته على pola@rasmy.co.','已复制，请发送到 pola@rasmy.co。'));
      }catch{
        const area=f.querySelector('#brief-copy')||add('textarea','');
        area.id='brief-copy';area.readOnly=true;area.dir='auto';area.rows=8;area.setAttribute('aria-label',subject);
        area.value=manualText();state.after(area);area.focus();area.select();
      }
    };
    mail.onclick=async()=>{
      if(!valid())return;
      save();
      const url='mailto:pola@rasmy.co?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(manualText());
      if(url.length>1850){
        if(typeof navigator.share==='function'){
          try{
            await navigator.share({title:subject,text:manualText()});
            show(t('Send to pola@rasmy.co in your chosen app.','عنوان الإرسال في تطبيقك هو pola@rasmy.co.','请在所选应用中发送至 pola@rasmy.co。'));
            return;
          }catch(error){if(error.name==='AbortError')return}
        }
        return eml();
      }
      show(t('Review and send in your mail app.','راجع الرسالة وابعتها من تطبيق بريدك.','请在邮件应用中确认并发送。'));
      location.href=url;
    };
    if(production||trial){
      extras.open=true;
      extras.querySelector('summary').textContent=t('Contact details','بيانات التواصل','联系方式');
      const label=add('label','brief-permission');
      consent=add('input','');consent.type='checkbox';
      label.append(consent,add('span','',t('RASMY may store my brief and email me about it.','موافق إن رسمي تحفظ الطلب وتتواصل معايا بخصوصه بالإيميل.','我同意 RASMY 保存需求并通过邮件联系我。')));
      buttons.before(label);
      const sendLabel=t('Send to RASMY','ابعته لرسمي','提交给 RASMY');
      submit=add('button','direct-request',sendLabel);
      buttons.prepend(submit);
      submit.onclick=async()=>{
        if(submit.disabled||accepted||!valid(true))return;
        if(!consent.checked){consent.focus();show(t('Please confirm we can contact you.','أكد موافقتك على التواصل.','请确认联系授权。'));return}
        const details=projectText();
        if(details.length>(trial?6500:1800)){
          sheet.open=true;
          show(t('The full brief exceeds the form limit. Use the email file to keep every selection.','الملخص أطول من الحد المسموح. اختار مسودة البريد عشان تحتفظ بكل التفاصيل.','需求超过长度限制，请使用邮件文件保留所有内容。'),true);return;
        }
        const type=categories.value;
        const data={name:value('name'),email:value('email'),company:value('company'),phone:'',location:value('location'),
          timeline:value('timeline'),consent:true,budget:'unsure',website:'',details,
          type:trial?type:({web:'other',product:'other',labs:'ailab'}[type]||type)};
        const prev=store('attempt');
        const fingerprint=JSON.stringify(data);
        const id=prev?.fingerprint===fingerprint?prev.id:crypto.randomUUID();
        store('attempt',{id,fingerprint});
        const controller=new AbortController();
        submit.textContent=t('Sending…','جاري الإرسال…','正在发送…');
        group.disabled=true;submit.disabled=true;show('');
        let timer;
        try{
          const delay=2700-(performance.now()-started);
          if(delay>0)await new Promise(resolve=>setTimeout(resolve,delay));
          timer=setTimeout(()=>controller.abort(),15500);
          const res=await fetch(trial?'/api/brief':'https://pola-j.vercel.app/api/intake/brief/v2',{
            method:'POST',credentials:'omit',referrerPolicy:'no-referrer',redirect:'error',cache:'no-store',
            headers:{'Content-Type':'application/json'},signal:controller.signal,
            body:JSON.stringify({...data,id,durationMs:Math.min(604800000,Math.floor(performance.now()-started))})
          });
          const result=await res.json();
          if(![200,201].includes(res.status)||result.ok!==true||typeof result.reference!=='string'||(trial&&(res.status!==201||result.status!=='accepted'))||!/^RB-[A-F0-9]{16}$/.test(result.reference))throw Error();
          accepted=true;reset();submit.textContent=t('Received','تم الاستلام','已收到');
          show(t('Your project has been registered. Reference ','سجّلنا طلبك. رقم المتابعة ','已登记需求。编号 ')+result.reference,true);
        }catch{
          show(t('Receipt unconfirmed. Your draft is here. Retry or use email.','ما قدرناش نأكد الاستلام. المسودة موجودة، جرّب تاني أو استخدم البريد.','无法确认收到，草稿已保留，请重试或使用邮件。'),true);
        }finally{
          clearTimeout(timer);
          if(!accepted){group.disabled=false;submit.disabled=false;submit.textContent=sendLabel}
        }
      };
    }else{
      const notice=add('p','trial-notice',t('Preview · Use sample details. You send from your mail app.','معاينة · جرّب ببيانات تجريبية. الإرسال من تطبيق البريد عندك.','预览 · 请用示例数据，在邮件应用里发送。'));
      buttons.before(notice);
    }
    f.addEventListener('submit',event=>event.preventDefault());
    group.disabled=false;
  }
  if (!window.RasmyTicket || document.readyState === 'loading') document.addEventListener('DOMContentLoaded',setup,{once:true});
  else setup();
})();

