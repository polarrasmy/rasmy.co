(() => {
 'use strict';
 const root = new URL('.',document.currentScript.src);
 const lang = document.documentElement.lang.split('-')[0];
 const t=(en,ar,zh)=>lang==='ar'?ar:lang==='zh'?zh:en;
 const page=(slug,extra='')=>new URL((lang==='en'?'':lang+'/')+slug+'.html'+extra,root).href;
 const found=(query,context=document)=>context.querySelector(query);
 const many=query=>Array.from(document.querySelectorAll(query));
 const make=(tag,c,text)=>{
   const el=document.createElement(tag); el.className=c;
   if(text)el.textContent=text;
   if(tag==='button')el.type='button';
   return el;
 };
 const storage=(key,data)=>{
   const bucket='rasmy.cut:'+root.pathname+':'+key;
   try{
     if(data===null){ sessionStorage.removeItem(bucket);return true }
     if(data!==undefined){
       sessionStorage.setItem(bucket,JSON.stringify({expires:Date.now()+7200000,data}));return true;
     }
     const item=JSON.parse(sessionStorage.getItem(bucket));
     if(item && item.expires>Date.now())return item.data;
     sessionStorage.removeItem(bucket);
   }catch{return false}
 };
 const items=new Map();
 function add(key,slug,src,label,tc='',extra=''){
   items.set(key,{key,url:page(slug,extra),src:new URL(src,root).href,label,tc,line:label+(tc?' · '+tc:'')});
 }
 for(const [key,[slug,src,...names]] of Object.entries(window.RasmyFilms||{}))add(key,slug,src,t(...names));
 add('siwa-1','film-867574295','siwa-walls.jpg',t('Siwa · Earthen walls','سيوة · الجدران الطينية','锡瓦 · 土墙'));
 add('siwa-2','film-869741265','siwa-palms.jpg',t('Siwa · Light through palms','سيوة · النور بين النخيل','锡瓦 · 椰枣树下的光'));
 add('king-web','case-king-long','king-compare.jpg',t('King Long · Model comparison','King Long · مقارنة الموديلات','金龙 · 车型比较'));
 for(const code of ['15','16']){
   const model=code==='16'?'Kingo 16':'King Long 15';
   add('king-'+code,'case-king-long','king-compare.jpg',model+' · '+t('Seat layout','توزيع المقاعد','座椅布局'),'','?model='+code+'#seats');
 }
 add('screen','index','siwa-detail.jpg',t('Siwa · Film, website and app','سيوة · الفيلم والموقع والتطبيق','锡瓦 · 影片、网站与应用'),'','#ticket-digital');
 add('king-app','unit-digital','king-site.jpg',t('King Long · Service app','King Long · تطبيق الصيانة','金龙 · 服务应用'));
 add('veltra','unit-products','portal.jpg',t('VELTRA · Check-in prototype','VELTRA · تجربة تسجيل الوصول','VELTRA · 签到原型'),'','#veltra');
 add('kenisty','unit-products','guest.jpg',t('Kenisty · Product','Kenisty · المنتج','Kenisty · 产品'),'','#kenisty');
 add('studio','unit-studio','cherry-card.webp',t('Studio · Sample editorial calendar','الاستوديو · نموذج خطة محتوى','工作室 · 内容日历示例'));
 add('ticket','unit-labs','lab-ink.jpg',t('The Ticket · From ink to film','التذكرة · من الحبر للفيلم','电影票 · 从速写到影片'));
 add('seat','last-seat','seat-window.webp',t('The Last Seat · Passenger calculator','الكرسي الفاضي · حساب الركاب','最后一座 · 乘客计算器'));
 [
   ['haval',0,'car-0',t('Opening','البداية','开场')],
   ['haval',1,'car-1',t('Headlight','الفانوس','前灯')],
   ['haval',5,'car-2',t('Cabin','المقصورة','车内')],
   ['haval',12,'car-3',t('Tail light','الضوء الخلفي','尾灯')],
   ['morshedy',35,'hall-2',t('The stage','المسرح','全景')],
   ['morshedy',49,'hall-3',t('The smile','الابتسامة','微笑')]
 ].forEach(([slug,sec,pic,caption])=>{
   const label=(slug==='haval'?'HAVAL Jolion Pro':t('Morshedy Live','حفلة المرشدي','Morshedy 现场'))+' · '+caption;
   const key=slug+'-'+sec;
   add(key,'case-'+slug,pic+'.jpg',label,'00:'+String(sec).padStart(2,'0'),'?frame='+key);
 });
 const clean=a=>[...new Set((Array.isArray(a)?a:[]).filter(k=>items.has(k)))];
 let pins=clean(storage('refs'));
 const picks=()=>pins.map(key=>items.get(key));
 const title=t('My ticket','تذكرتي','我的票根');
 const icon='<svg width="23" height="19" viewBox="0 0 30 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M1 1h28v5.5a3.5 3.5 0 0 0 0 7V19H1v-5.5a3.5 3.5 0 0 0 0-7Z"/><path stroke-dasharray="2 2" d="M20 1v18"/></svg>';
 const trigger=make('button','ticket-open');
 trigger.innerHTML=icon+'<span></span>';
 trigger.setAttribute('aria-haspopup','dialog'); trigger.title=title;
 found('.head .navend')?.prepend(trigger);
 const modal=make('dialog','my-ticket');
 modal.setAttribute('aria-labelledby','ticket-label');
 const top=make('div','ticket-top');
 const h=make('h2','',title); h.id='ticket-label';
 const close=make('button','ticket-x','×');
 close.setAttribute('aria-label',t('Close','إغلاق','关闭'));
 close.onclick=()=>modal.close();
 top.append(h,close);
 const help=make('p','ticket-hint',t('Saved in this tab for two hours. Choose a frame to revisit it.','اختياراتك محفوظة في التبويب ده لمدة ساعتين. اختار لقطة عشان ترجع لها.','在当前标签页保存两小时。点按画面重新查看。'));
 const list=make('div','ticket-list');
 const compose=make('a','ticket-compose',t('Create my brief','جهّز طلب المشروع','整理项目需求'));
 compose.href=page('contact','?ticket=1');
 if(found('#brief')) compose.onclick=e=>{e.preventDefault();modal.close();found('#brief').scrollIntoView({block:'start'})};
 modal.append(top,help,list,compose);
 modal.addEventListener('click',e=>{
   const r=modal.getBoundingClientRect();
   if(e.target===modal&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))modal.close();
 });
 document.body.append(modal);
 trigger.onclick=()=>{renderList(list);modal.showModal()};
 function renderList(box){
   box.replaceChildren();
   picks().forEach(({key,url,label,tc,src,line},i)=>{
     const row=make('div','ticket-entry');
     const a=make('a','ticket-link');a.href=url;
     const image=make('img','');image.alt='';image.loading='lazy';image.referrerPolicy='no-referrer';image.src=src;
     image.onerror=()=>{image.onerror=null;image.src=new URL('the-ticket.jpg',root).href};
     const copy=make('span','');copy.append(make('bdi','',label));
     if(tc){const time=make('time','',tc);time.dir='ltr';copy.append(time)}
     a.append(image,copy);
     const remove=make('button','ticket-x','×');
     remove.setAttribute('aria-label',t('Remove ','احذف ','移除 ')+line);
     remove.onclick=()=>{
       toggle(key);
       const next=box.querySelectorAll('button');
       (next[i]||next[next.length-1]||(modal.open?close:found('#brief textarea')))?.focus({preventScroll:true});
     };
     row.append(a,remove);box.append(row);
   });
 }
 function update(){
   trigger.hidden=!pins.length;
   found('span',trigger).textContent=String(pins.length);
   trigger.setAttribute('aria-label',title+' · '+pins.length);
   many('.save-moment[data-moment]').forEach(btn=>{
     const k=btn.dataset.moment, item=items.get(k);
     if(!item){btn.hidden=true;return}
     btn.hidden=false;
     const active=pins.includes(k);
     const label=active?t('On my ticket','في تذكرتي','已收藏'):t('Save to ticket','احفظ في تذكرتك','存入票根');
     btn.setAttribute('aria-pressed',String(active));
     btn.setAttribute('aria-label',label+' · '+item.line);
     btn.innerHTML=icon;
     btn.append(make('span','',label));
     if(item.tc){const time=make('time','',item.tc);time.dir='ltr';btn.append(time)}
     if(active)btn.append(make('span','tick','✓'));
   });
   if(modal.open){
     if(!pins.length)modal.close();else renderList(list);
   }
   document.dispatchEvent(new CustomEvent('rasmy:ticket'));
 }
 let volatile=false;
 function toggle(key){
   pins=pins.includes(key)?pins.filter(v=>v!==key):[...pins,key];
   volatile=!storage('refs',pins);
   if(volatile)help.textContent=t('Storage is off. These picks only last on this page.','الحفظ مقفول في المتصفح. الاختيارات متاحة في الصفحة دي بس.','存储已停用，收藏仅在本页有效。');
   update();
   if(!trigger.hidden&&!found('html.no-motion')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)
      trigger.animate?.([{transform:'translateY(2px)'},{transform:'translateY(-3px)'},{transform:'none'}],{duration:380});
 }
 function pin(where,key){
   if(!where||found('.save-moment',where))return;
   const b=make('button','save-moment');b.dataset.moment=key;where.append(b);return b;
 }
 pin(found('.ls-plan .ls-intro'),'seat');
 pin(found('#pass-the-ticket .ec-type'),'ticket');
 pin(found('#pass-haval .ec-type'),'film-1075680719');
 pin(found('#pass-morshedy .ec-type'),'film-937385349');
 pin(found('#pass-king-long .ms-copy'),'king-web');
 pin(found('#pass-digital .mx-copy'),'screen');
 const heart=found('.mx-save');
 if(heart){
   const syncStar=()=>{
     const saved=pins.includes('screen');
     heart.setAttribute('aria-pressed',String(saved));
     found('span',heart).textContent=saved?heart.dataset.on:heart.dataset.off;
   };
   heart.addEventListener('click',()=>toggle('screen'));
   document.addEventListener('rasmy:ticket',syncStar);
 }
 function syncModel(){
    const value=new URLSearchParams(location.search).get('model');
    const chip=found('#pass-king-long .save-moment')||found('.kg-end .save-moment');
    if(chip)chip.dataset.moment=['15','16'].includes(value)?'king-'+value:'king-web';
 }
 syncModel();
 document.addEventListener('rasmy:model',()=>{syncModel();update()});
 pin(found('#pass-products .mv-copy'),'veltra');
 pin(found('#siwa .v4-travel'),'siwa-2');
 const shots=many('.rush-reel button[data-start]');
 if(shots.length){
   const kind=found('.rush-car')?'haval':'morshedy';
   const contact=found('.rush-credit a.noteline');
   const key=b=>kind+'-'+Number(found('span',b).textContent.split(':').pop());
   const save=pin(found('.rush-controls'),kind==='haval'?'film-1075680719':'film-937385349');
   function select(b){
      const k=key(b);
      if(!items.has(k))return;
      save.dataset.moment=k;
      for(const a of [contact,...many('[data-locale]')].filter(Boolean)){
        const url=new URL(a.href);
        url.searchParams.set(a===contact?'moment':'frame',k);a.href=url.href;
      }
      update();
   }
   shots.forEach(b=>b.addEventListener('click',()=>select(b)));
   const incoming=new URLSearchParams(location.search).get('frame');
   shots.find(b=>key(b)===incoming)?.click();
 }
 document.addEventListener('click',e=>{
   const b=e.target.closest('button.save-moment');
   if(b&&items.has(b.dataset.moment)){e.preventDefault();toggle(b.dataset.moment)}
 });
 window.RasmyTicket={get:key=>items.get(key),picks,renderList,storage,clean};
 document.addEventListener('rasmy:moments',update);
 window.addEventListener('pageshow',e=>{if(e.persisted&&!volatile){pins=clean(storage('refs'));update()}});
 update();
 const last=found('.reveal-print');
 if(last && 'IntersectionObserver' in window){
   new IntersectionObserver(([entry])=>{
     if(entry.isIntersecting&&!found('html.no-motion'))last.classList.add('develop');
     else last.classList.remove('develop');
   },{threshold:.28}).observe(last);
 }
})();
