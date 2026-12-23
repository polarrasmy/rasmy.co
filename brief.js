// No cookies, URL parameters, local storage or background sends.
(() => {
  const f = document.getElementById('brief');
  const field = key => f.elements.namedItem(key);
  const state = document.querySelector('#brief-state');
  const group = f.querySelector('fieldset');
  const show = (msg,focus=false) => {
    state.textContent = msg;
    if (focus) state.focus();
  };
  let attempt, busy=false, started=performance.now();
  const report = (key, msg) => {
    field(key).setCustomValidity(msg);
    field(key).reportValidity();
    field(key).setCustomValidity('');
  };
  const value = name => field(name).value.trim();
  const label = name => field(name).selectedOptions[0].textContent;
  function manualText(){
    return ['Production brief',value('name'),value('company'),value('email'),value('phone'),
      label('type'),label('budget'),value('location'),value('timeline'),'\n'+value('details')].filter(Boolean).join('\n');
  }
  document.querySelectorAll('[data-project]').forEach(link=>link.addEventListener('click',()=>{
    if (!busy) field('type').value=link.dataset.project;
  }));
  f.querySelectorAll('[data-send]').forEach(b=>b.addEventListener('click',async()=>{
    const note=manualText();
    if(b.dataset.send==='copy'){
      try {await navigator.clipboard.writeText(note);show('Brief copied. Paste it in a message to send.');}
      catch {show('Select your text and copy it manually.');}
      return;
    }
    const wa=b.dataset.send==='whatsapp';
    const url=(wa?'https://wa.me/201222207815?text=':'mailto:pola@rasmy.co?subject=Production%20brief&body=')+encodeURIComponent(note);
    if(url.length>1900) return show('This brief is long. Copy the text, then paste it in your email or WhatsApp.',true);
    show('Review your message in the app and press send there.');
    if(wa)window.open(url,'_blank','noopener,noreferrer');
    else window.location.href=url;
  }));
  f.addEventListener('submit',async event=>{
    event.preventDefault();
    if(busy)return;
    for(const k of ['name','details']) if(!value(k))return report(k,'Please fill in this field.');
    if (!value('phone')&&!value('email'))return report('email','Add your email or phone number.');
    if(value('email')&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value('email')))return report('email','Check your email address.');
    if(value('phone')&&!/^\+?[0-9]{7,15}$/.test(value('phone').replace(/[() .-]/g,'')))return report('phone','Check your phone number and country code.');
    for(const k of ['name','company']) if(/^[=+@-]/.test(value(k)))return report(k,'Start with a name or a letter.');
    if(!['https://rasmy.co','https://www.rasmy.co'].includes(location.origin)||!window.crypto?.randomUUID)
      return show('Direct submission is unavailable in this preview or browser. No data was sent.',true);
    const data=Object.fromEntries(new FormData(f));
    data.consent=field('consent').checked;
    const key=JSON.stringify(data);
    if(attempt?.key!==key)attempt={id:crypto.randomUUID(),key};

    busy=true;
    group.disabled=true;
    show('Sending your brief…');
    const controller=new AbortController();
    let timer;
    try{
      const delay=2600-(performance.now()-started);
      if(delay>0 && delay<=2600)await new Promise(done=>setTimeout(done,delay));
      const body=JSON.stringify({...data,id:attempt.id,durationMs:Math.round(performance.now()-started)});
      timer=setTimeout(()=>controller.abort(),12000);
      const response=await fetch('https://pola-j.vercel.app/api/intake/brief/v2',{
        method:'POST',credentials:'omit',redirect:'error',referrerPolicy:'no-referrer',
        headers:{'Content-Type':'application/json'},body,signal:controller.signal
      });
      if(response.status===429)return show('Too many attempts. Please try again later or use email.',true);
      if(response.status===400){started=performance.now();return show('Check your details and try again. You can also use email.',true);}
      const receipt=await response.json();
      if(![200,201].includes(response.status)||receipt?.ok!==true||!/^RB-[0-9A-F]{16}$/.test(receipt.reference))throw Error();
      f.reset();attempt=undefined;started=performance.now();
      show('Brief received. Save your reference '+receipt.reference+'. We will use your contact details to follow up.',true);
    }catch{
      show('We could not confirm receipt. Retry with the same details or copy your brief and email us.',true);
    }finally{
      clearTimeout(timer);busy=false;group.disabled=false;
    }
  });
  group.disabled=false;
})();
