// Shared helpers: scroll reveal.
(function(){
  function initReveal(){
    const els=document.querySelectorAll('.reveal');
    const io=new IntersectionObserver((entries)=>{
      entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})
    },{threshold:0.12});
    els.forEach(el=>io.observe(el));
    // Infographics animate when they scroll into view; without IO support they show immediately.
    const igs=document.querySelectorAll('.ig');
    if(!('IntersectionObserver' in window)){igs.forEach(e=>e.classList.add('in'));return}
    const io2=new IntersectionObserver((entries)=>{
      entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io2.unobserve(e.target)}})
    },{threshold:0.2});
    igs.forEach(el=>io2.observe(el));
  }
  document.addEventListener('DOMContentLoaded',initReveal);
  // Homepage hero: a different happy partner on every visit, then a slow crossfade.
  function heroRotate(){
    var st=document.querySelector('.hp-stage');if(!st)return;
    var sl=st.querySelectorAll('.hp-slide'),pp=document.querySelectorAll('.hp-pip'),n=sl.length,cur=0,t=null;
    function show(i){sl[cur].classList.remove('on');if(pp[cur])pp[cur].classList.remove('on');cur=(i+n)%n;
      var im=sl[cur].querySelector('img');if(im&&im.loading==='lazy')im.loading='eager';
      sl[cur].classList.add('on');if(pp[cur])pp[cur].classList.add('on')}
    show(Math.floor(Math.random()*n));
    var still=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function go(){if(still)return;clearInterval(t);t=setInterval(function(){if(!document.hidden)show(cur+1)},5500)}
    pp.forEach(function(b){b.addEventListener('click',function(){show(+b.getAttribute('data-i'));go()})});
    st.addEventListener('mouseenter',function(){clearInterval(t)});st.addEventListener('mouseleave',go);
    go();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',heroRotate);else heroRotate();
  // Mobile menu: below 900px the top links are hidden, so build a full-screen menu from them.
  function mobileNav(){
    var inner=document.querySelector('.nav-inner'),links=document.querySelector('.nav-links');if(!inner||!links||document.querySelector('.nav-burger'))return;
    var btn=document.createElement('button');btn.type='button';btn.className='nav-burger';btn.textContent='Menu';btn.setAttribute('aria-expanded','false');
    var m=document.createElement('nav');m.className='mnav';m.setAttribute('aria-label','Mobile menu');
    function link(a,cls){var x=document.createElement('a');x.href=a.getAttribute('href');x.textContent=a.textContent.replace(/\s+/g,' ').trim();if(cls)x.className=cls;return x}
    Array.prototype.forEach.call(links.children,function(el){
      if(el.classList.contains('nav-dropdown')){
        var h=document.createElement('div');h.className='mnav-h';h.textContent=(el.querySelector('.nav-dropdown-trigger')||{}).textContent||'Industries';m.appendChild(h);
        el.querySelectorAll('.nav-dropdown-menu > .nav-dd-item, .nav-dropdown-menu > .nav-dd-group').forEach(function(it){
          var a=it.classList.contains('nav-dd-group')?it.querySelector('.nav-dd-item'):it;
          var x=document.createElement('a');x.href=a.getAttribute('href');x.textContent=(a.querySelector('.nav-dd-title')||a).textContent.trim();m.appendChild(x);
          var subs=it.querySelector('.nav-dd-subs');
          if(subs){var w=document.createElement('div');w.className='mnav-subs';subs.querySelectorAll('a').forEach(function(s){w.appendChild(link(s))});m.appendChild(w)}
        });
        var h2=document.createElement('div');h2.className='mnav-h';h2.textContent='Company';m.appendChild(h2);
      } else if(el.tagName==='A'){m.appendChild(link(el,el.classList.contains('btn')?'mnav-cta':''))}
    });
    inner.appendChild(btn);document.body.appendChild(m);
    btn.addEventListener('click',function(){
      var open=!m.classList.contains('open');m.classList.toggle('open',open);
      var nb=document.querySelector('nav.nav');if(nb)m.style.top=Math.max(0,nb.getBoundingClientRect().bottom)+'px';
      btn.textContent=open?'Close':'Menu';btn.setAttribute('aria-expanded',String(open));document.body.style.overflow=open?'hidden':'';
    });
    m.addEventListener('click',function(e){if(e.target.tagName==='A'){m.classList.remove('open');document.body.style.overflow='';btn.textContent='Menu'}});
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mobileNav);else mobileNav();
  // Click-to-play YouTube tiles: the player (and its cookies) loads only on click.
  // A page with a big stage tile plays every other video in the stage (swapping
  // places); a grid without a stage opens a large overlay; the chat plays inline.
  function frame(id,title){
    var f=document.createElement('div');f.className='yt-frame';
    f.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&modestbranding=1" title="'+(title||'Video').replace(/"/g,'')+'" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
    return f;
  }
  function thumbBtn(id,title,time){
    var b=document.createElement('button');b.className='yt-lite';b.type='button';b.setAttribute('data-yt',id);b.setAttribute('aria-label','Play video: '+title);
    b.innerHTML='<img src="https://i.ytimg.com/vi/'+id+'/hqdefault.jpg" alt="'+title.replace(/"/g,'')+'" width="480" height="360" loading="lazy" decoding="async"/><span class="yt-play">Play</span><span class="yt-time">'+time+'</span>';
    return b;
  }
  function media(card){return card.querySelector('.yt-lite,.yt-frame')}
  function toStage(stage,card){
    var sid=stage.getAttribute('data-yt'),stime=stage.getAttribute('data-time'),scap=stage.querySelector('figcaption').innerHTML;
    var cid=card.getAttribute('data-yt'),ctime=card.getAttribute('data-time'),ccap=card.querySelector('figcaption').innerHTML;
    var ctitle='Unotag - '+card.querySelector('figcaption strong').textContent,stitle='Unotag - '+stage.querySelector('figcaption strong').textContent;
    media(stage).replaceWith(frame(cid,ctitle));
    stage.setAttribute('data-yt',cid);stage.setAttribute('data-time',ctime);stage.querySelector('figcaption').innerHTML=ccap;
    media(card).replaceWith(thumbBtn(sid,stitle,stime));
    card.setAttribute('data-yt',sid);card.setAttribute('data-time',stime);card.querySelector('figcaption').innerHTML=scap;
    stage.scrollIntoView({behavior:'smooth',block:'center'});
  }
  function overlay(id,title){
    var o=document.createElement('div');o.className='yt-overlay';o.setAttribute('role','dialog');o.setAttribute('aria-label',title);
    o.innerHTML='<div class="yt-overlay-box"><button class="yt-close" type="button" aria-label="Close video">Close</button></div>';
    o.querySelector('.yt-overlay-box').appendChild(frame(id,title));
    function close(){o.remove();document.removeEventListener('keydown',esc)}
    function esc(e){if(e.key==='Escape')close()}
    o.addEventListener('click',function(e){if(e.target===o||e.target.classList.contains('yt-close'))close()});
    document.addEventListener('keydown',esc);document.body.appendChild(o);o.querySelector('.yt-close').focus();
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.yt-lite');if(!b)return;
    var id=b.getAttribute('data-yt'),title=b.getAttribute('aria-label')||'Video';title=title.replace(/^Play video: /,'');
    var card=b.closest('.yt-card'),scope=b.closest('section')||document;
    var stage=scope.querySelector('.yt-card.big')||(b.closest('.uchat-panel')?null:document.querySelector('.yt-card.big'));
    if(!b.closest('.uchat-panel')&&card){
      if(stage&&stage!==card){toStage(stage,card);return}
      if(!stage&&!b.closest('.yt-inline')){overlay(id,title);return}
    }
    b.replaceWith(frame(id,title));
  });
})();

// Unotag assistant — multilingual text chat via the Sushma worker.
// The regex KB below is the OFFLINE FALLBACK only (worker down / blocked).
(function(){
  var WORKER='https://sushma-ai.tomohitambani.workers.dev';
  var KB=[
    {k:/price|pricing|cost|charge|₹|rupee/i,a:"Pricing is based on monthly active users — from ₹30,000/month for pilots up to ₹3,00,000/month for enterprise programs. See the <a href='/pricing.html'>pricing page</a> for full bands. For a custom quote, email <a href='mailto:support@unomok.com'>support@unomok.com</a>."},
    {k:/demo|trial|pilot|sandbox|start/i,a:"We can mirror your channel structure in a sandbox within 48 hours and run a 90-day pilot. Use the <a href='/contact.html'>contact page</a> or email <a href='mailto:support@unomok.com'>support@unomok.com</a> to get started."},
    {k:/qr|scan|counterfeit|fake|genuine|trace/i,a:"Unotag runs per-pack cryptographic QR programs — loyalty rewards, anti-counterfeit verification and supply-chain traceability on one code. See <a href='/solutions/anti-counterfeit.html'>Anti-Counterfeit</a> and <a href='/solutions/supply-chain-traceability.html'>Traceability</a>."},
    {k:/retailer|kirana|counter|shop/i,a:"Our <a href='/solutions/retailer-loyalty-program.html'>retailer loyalty programs</a> reward kiranas and counters via invoice uploads or QR scans, with instant UPI payouts and WhatsApp enrolment in 11 languages."},
    {k:/dealer|distributor|scheme|slab|incentive/i,a:"We run <a href='/solutions/sales-incentive-programs.html'>dealer incentive schemes</a> — slabs, contests, live leaderboards and automated payouts with TDS handled. Also see <a href='/features/dealer-incentives.html'>Dealer Incentives</a>."},
    {k:/mason|electrician|painter|carpenter|plumber|mechanic|influencer/i,a:"Our <a href='/solutions/influencer-loyalty-program.html'>influencer loyalty programs</a> reward masons, electricians, painters, plumbers and mechanics with QR scan rewards paid to UPI in seconds."},
    {k:/warranty/i,a:"Yes — <a href='/solutions/digital-warranty-management.html'>digital warranty management</a>: scan-to-register warranties, automated claims and service tracking."},
    {k:/whatsapp|language|hindi|vernacular/i,a:"Unotag is WhatsApp-first with support for 11 Indian languages including voice-led flows — no app install needed. See the <a href='/features/whatsapp-portal.html'>WhatsApp Portal</a>."},
    {k:/contact|email|phone|call|number|reach|sales|talk|human|support/i,a:"Call or WhatsApp the team on <a href='tel:+919535353738'>+91 9535353738</a>, email <a href='mailto:support@unomok.com'>support@unomok.com</a>, or use the <a href='/contact.html'>contact page</a>."},
    {k:/industr|pharma|cosmetic|fmcg|apparel|automotive|cement|paint|agri|fertilizer/i,a:"We serve building materials, FMCG, electronics, automotive parts, pharmaceuticals, cosmetics, chemicals & fertilizers and apparel & hosiery. Browse the Industries menu, or email <a href='mailto:support@unomok.com'>support@unomok.com</a> with your category."}
  ];
  // Product videos (YouTube @unotag1777); same list as scripts/videos.py.
  var VIDEOS=[
    {id:'aXyK01HGw0c',t:'Make Your Business a Super Business',d:'1:35',k:/super|brand|win|compet|grow|overview|what is unotag|intro/i},
    {id:'5oFN2lsXkwo',t:'One Platform For Your Channel',d:'1:34',k:/platform|channel/i},
    {id:'37_KJvACot0',t:'Orders, Ledger, Incentives',d:'1:27',k:/order|ledger|single app|one app|retailer/i},
    {id:'AVrXhiBzRFU',t:'Every Dealer Always Knows',d:'1:35',k:/dealer|progress|target|complet|visib/i},
    {id:'CQeowZplGLM',t:'The Scheme Calculator',d:'1:26',k:/scheme|calculat|slab|incentive|payout/i}
  ];
  var VIDEO_ASK=/video|demo|watch|show me|youtube|वीडियो|विडियो|डेमो|व्हिडिओ|વિડિયો|ভিডিও|வீடியோ|వీడియో|ವಿಡಿಯೋ|വീഡിയോ|ਵੀਡੀਓ|dikhao|dikhaiye/i;
  var FALLBACK="I may not have that answer here — please email <a href='mailto:support@unomok.com'>support@unomok.com</a> and the team will get back to you quickly.";
  // Languages: value sent to the worker, BCP-47 code for speech recognition,
  // native label, localized greeting (the discovery question), quick chips,
  // mic labels. The 5th chip always opens the lead form.
  var LANGS=[
    {v:'English',vid:'Watch videos',c:'en-IN',l:'English',
     g:"Namaste! I'm the Unotag assistant. What kind of loyalty program are you looking for — dealer schemes, retailer loyalty, or rewards for electricians and plumbers?",
     q:['Dealer schemes','Retailer loyalty','Electrician rewards','QR anti-counterfeit','Talk to sales'],mic:'Speak',lis:'Listening…'},
    {v:'Hindi',vid:'वीडियो देखें',c:'hi-IN',l:'हिन्दी',
     g:"नमस्ते! मैं यूनोटैग असिस्टेंट हूं। आप किस तरह का लॉयल्टी प्रोग्राम ढूंढ रहे हैं — डीलर स्कीम, रिटेलर लॉयल्टी, या इलेक्ट्रीशियन-प्लंबर रिवॉर्ड?",
     q:['डीलर स्कीम','रिटेलर लॉयल्टी','इलेक्ट्रीशियन रिवॉर्ड','QR एंटी-काउंटरफिट','सेल्स से बात करें'],mic:'बोलिए',lis:'सुन रही हूं…'},
    {v:'Marathi',vid:'व्हिडिओ पहा',c:'mr-IN',l:'मराठी',
     g:"नमस्कार! मी युनोटॅग असिस्टंट. तुम्ही कोणत्या प्रकारचा लॉयल्टी प्रोग्राम शोधत आहात — डीलर स्कीम, रिटेलर लॉयल्टी, की इलेक्ट्रिशियन-प्लंबर रिवॉर्ड?",
     q:['डीलर स्कीम','रिटेलर लॉयल्टी','इलेक्ट्रिशियन रिवॉर्ड','QR अँटी-काउंटरफिट','सेल्सशी बोला'],mic:'बोला',lis:'ऐकत आहे…'},
    {v:'Gujarati',vid:'વિડિયો જુઓ',c:'gu-IN',l:'ગુજરાતી',
     g:"નમસ્તે! હું યુનોટેગ આસિસ્ટન્ટ છું. તમે કેવો લોયલ્ટી પ્રોગ્રામ શોધી રહ્યા છો — ડીલર સ્કીમ, રિટેલર લોયલ્ટી કે ઇલેક્ટ્રિશિયન-પ્લમ્બર રિવોર્ડ?",
     q:['ડીલર સ્કીમ','રિટેલર લોયલ્ટી','ઇલેક્ટ્રિશિયન રિવોર્ડ','QR એન્ટી-કાઉન્ટરફિટ','સેલ્સ સાથે વાત કરો'],mic:'બોલો',lis:'સાંભળી રહી છું…'},
    {v:'Bengali',vid:'ভিডিও দেখুন',c:'bn-IN',l:'বাংলা',
     g:"নমস্কার! আমি ইউনোট্যাগ অ্যাসিস্ট্যান্ট। আপনি কী ধরনের লয়্যালটি প্রোগ্রাম খুঁজছেন — ডিলার স্কিম, রিটেলার লয়্যালটি, না ইলেকট্রিশিয়ান-প্লাম্বার রিওয়ার্ড?",
     q:['ডিলার স্কিম','রিটেলার লয়্যালটি','ইলেকট্রিশিয়ান রিওয়ার্ড','QR নকল-রোধ','সেলসের সাথে কথা বলুন'],mic:'বলুন',lis:'শুনছি…'},
    {v:'Tamil',vid:'வீடியோ பாருங்கள்',c:'ta-IN',l:'தமிழ்',
     g:"வணக்கம்! நான் யுனோடேக் உதவியாளர். நீங்கள் எந்த வகையான லாயல்டி புரோகிராம் தேடுகிறீர்கள் — டீலர் ஸ்கீம், ரீடெய்லர் லாயல்டி, அல்லது எலக்ட்ரீஷியன்-பிளம்பர் ரிவார்டு?",
     q:['டீலர் ஸ்கீம்','ரீடெய்லர் லாயல்டி','எலக்ட்ரீஷியன் ரிவார்டு','QR போலி-தடுப்பு','சேல்ஸுடன் பேச'],mic:'பேசுங்கள்',lis:'கேட்கிறேன்…'},
    {v:'Telugu',vid:'వీడియో చూడండి',c:'te-IN',l:'తెలుగు',
     g:"నమస్తే! నేను యునోటాగ్ అసిస్టెంట్. మీరు ఎలాంటి లాయల్టీ ప్రోగ్రామ్ కోసం చూస్తున్నారు — డీలర్ స్కీమ్, రిటైలర్ లాయల్టీ, లేదా ఎలక్ట్రీషియన్-ప్లంబర్ రివార్డ్స్?",
     q:['డీలర్ స్కీమ్','రిటైలర్ లాయల్టీ','ఎలక్ట్రీషియన్ రివార్డ్స్','QR యాంటీ-కౌంటర్‌ఫిట్','సేల్స్‌తో మాట్లాడండి'],mic:'మాట్లాడండి',lis:'వింటున్నాను…'},
    {v:'Kannada',vid:'ವಿಡಿಯೋ ನೋಡಿ',c:'kn-IN',l:'ಕನ್ನಡ',
     g:"ನಮಸ್ತೆ! ನಾನು ಯುನೋಟ್ಯಾಗ್ ಅಸಿಸ್ಟೆಂಟ್. ನೀವು ಯಾವ ರೀತಿಯ ಲಾಯಲ್ಟಿ ಪ್ರೋಗ್ರಾಂ ಹುಡುಕುತ್ತಿದ್ದೀರಿ — ಡೀಲರ್ ಸ್ಕೀಮ್, ರಿಟೇಲರ್ ಲಾಯಲ್ಟಿ, ಅಥವಾ ಎಲೆಕ್ಟ್ರಿಷಿಯನ್-ಪ್ಲಂಬರ್ ರಿವಾರ್ಡ್?",
     q:['ಡೀಲರ್ ಸ್ಕೀಮ್','ರಿಟೇಲರ್ ಲಾಯಲ್ಟಿ','ಎಲೆಕ್ಟ್ರಿಷಿಯನ್ ರಿವಾರ್ಡ್','QR ನಕಲಿ-ತಡೆ','ಸೇಲ್ಸ್ ಜೊತೆ ಮಾತನಾಡಿ'],mic:'ಮಾತನಾಡಿ',lis:'ಕೇಳುತ್ತಿದ್ದೇನೆ…'},
    {v:'Malayalam',vid:'വീഡിയോ കാണൂ',c:'ml-IN',l:'മലയാളം',
     g:"നമസ്തേ! ഞാൻ യുനോടാഗ് അസിസ്റ്റന്റ്. ഏത് തരം ലോയൽറ്റി പ്രോഗ്രാം ആണ് നിങ്ങൾ തിരയുന്നത് — ഡീലർ സ്കീം, റീട്ടെയ്‌ലർ ലോയൽറ്റി, അതോ ഇലക്ട്രീഷ്യൻ-പ്ലംബർ റിവാർഡോ?",
     q:['ഡീലർ സ്കീം','റീട്ടെയ്‌ലർ ലോയൽറ്റി','ഇലക്ട്രീഷ്യൻ റിവാർഡ്','QR വ്യാജ-തടയൽ','സെയിൽസുമായി സംസാരിക്കൂ'],mic:'സംസാരിക്കൂ',lis:'കേൾക്കുന്നു…'},
    {v:'Punjabi',vid:'ਵੀਡੀਓ ਦੇਖੋ',c:'pa-IN',l:'ਪੰਜਾਬੀ',
     g:"ਸਤ ਸ੍ਰੀ ਅਕਾਲ! ਮੈਂ ਯੂਨੋਟੈਗ ਅਸਿਸਟੈਂਟ ਹਾਂ। ਤੁਸੀਂ ਕਿਸ ਤਰ੍ਹਾਂ ਦਾ ਲਾਇਲਟੀ ਪ੍ਰੋਗਰਾਮ ਲੱਭ ਰਹੇ ਹੋ — ਡੀਲਰ ਸਕੀਮ, ਰਿਟੇਲਰ ਲਾਇਲਟੀ, ਜਾਂ ਇਲੈਕਟ੍ਰੀਸ਼ੀਅਨ-ਪਲੰਬਰ ਰਿਵਾਰਡ?",
     q:['ਡੀਲਰ ਸਕੀਮ','ਰਿਟੇਲਰ ਲਾਇਲਟੀ','ਇਲੈਕਟ੍ਰੀਸ਼ੀਅਨ ਰਿਵਾਰਡ','QR ਐਂਟੀ-ਕਾਊਂਟਰਫਿਟ','ਸੇਲਜ਼ ਨਾਲ ਗੱਲ ਕਰੋ'],mic:'ਬੋਲੋ',lis:'ਸੁਣ ਰਹੀ ਹਾਂ…'}
  ];
  var css=".uchat-btn{position:fixed;bottom:24px;right:24px;width:56px;height:56px;border-radius:50%;background:#1E40AF;color:#fff;border:none;cursor:pointer;box-shadow:0 8px 24px rgba(15,23,42,.3);z-index:9999;display:flex;align-items:center;justify-content:center;transition:.2s}.uchat-btn:hover{transform:scale(1.06)}.uchat-panel{position:fixed;bottom:92px;right:24px;width:340px;max-width:calc(100vw - 32px);height:480px;background:#fff;border:1px solid #E2E8F0;border-radius:16px;box-shadow:0 24px 64px rgba(15,23,42,.25);z-index:9999;display:none;flex-direction:column;overflow:hidden;font-family:'Plus Jakarta Sans',sans-serif}.uchat-panel.open{display:flex}.uchat-head{background:#0F172A;color:#fff;padding:12px 14px;font-weight:700;font-size:14px;display:flex;align-items:center;gap:8px}.uchat-head .ttl{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.uchat-head select{background:#1E293B;color:#E2E8F0;border:1px solid #334155;border-radius:8px;font-size:11.5px;padding:4px 6px;font-family:inherit;max-width:96px;outline:none;cursor:pointer}.uchat-head .vtog{background:#1E293B;color:#E2E8F0;border:1px solid #334155;border-radius:8px;font-size:11px;padding:4px 8px;cursor:pointer;font-family:inherit;white-space:nowrap}.uchat-head .vtog.off{color:#64748B}.uchat-head .x{background:none;border:none;color:#94A3B8;cursor:pointer;font-size:18px;line-height:1;padding:0 2px}.uchat-body{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}.uchat-msg{max-width:85%;padding:10px 14px;border-radius:12px;font-size:13px;line-height:1.5}.uchat-msg.bot{background:#F1F5F9;color:#0F172A;align-self:flex-start;border-bottom-left-radius:4px}.uchat-msg.vids{max-width:100%;width:100%;display:flex;flex-direction:column;gap:6px}.uchat-msg.vids .yt-lite{border-radius:10px}.uchat-vcap{font-weight:700;font-size:12.5px;margin-bottom:6px}.uchat-vt{font-size:13px}.uchat-msg.user{background:#1E40AF;color:#fff;align-self:flex-end;border-bottom-right-radius:4px}.uchat-msg a{color:#2563EB;font-weight:600}.uchat-msg.bot a{text-decoration:underline}.uchat-msg.typing span{display:inline-block;width:5px;height:5px;margin:0 1.5px;border-radius:50%;background:#94A3B8;animation:uchatb 1s infinite}.uchat-msg.typing span:nth-child(2){animation-delay:.15s}.uchat-msg.typing span:nth-child(3){animation-delay:.3s}@keyframes uchatb{0%,60%,100%{opacity:.3}30%{opacity:1}}.uchat-quick{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 8px}.uchat-quick button{border:1px solid #CBD5E1;background:#fff;border-radius:999px;padding:6px 12px;font-size:12px;cursor:pointer;color:#1E40AF;font-weight:600;font-family:inherit}.uchat-quick button:hover{background:#EFF6FF}.uchat-input{display:flex;border-top:1px solid #E2E8F0;align-items:stretch}.uchat-input input{flex:1;min-width:0;border:none;padding:12px 14px;font-size:13px;outline:none;font-family:inherit}.uchat-input .mic{border:none;background:#fff;color:#1E40AF;padding:0 10px;cursor:pointer;font-weight:700;font-size:12px;font-family:inherit;border-left:1px solid #E2E8F0;white-space:nowrap}.uchat-input .mic.listening{background:#FEF2F2;color:#B91C1C}.uchat-input .go{border:none;background:#1E40AF;color:#fff;padding:0 16px;cursor:pointer;font-weight:700;font-size:13px;font-family:inherit}.uchat-lead{border-top:1px solid #E2E8F0;padding:12px 14px;background:#F8FAFC;display:none}.uchat-lead.open{display:block}.uchat-lead h4{margin:0 0 3px;font-size:13px;color:#0F172A;font-weight:800}.uchat-lead p{margin:0 0 10px;font-size:11.5px;color:#64748B;line-height:1.45}.uchat-lead input{width:100%;border:1px solid #CBD5E1;border-radius:9px;padding:9px 11px;font-size:12.5px;font-family:inherit;margin-bottom:7px;outline:none;background:#fff;color:#0F172A}.uchat-lead input:focus{border-color:#1E40AF;box-shadow:0 0 0 3px rgba(30,64,175,.12)}.uchat-lead input[aria-invalid='true']{border-color:#DC2626;background:#FEF2F2}.uchat-lead .uchat-hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}.uchat-lead button.send{width:100%;border:none;background:#1E40AF;color:#fff;border-radius:9px;padding:10px;font-size:12.5px;font-weight:700;cursor:pointer;font-family:inherit}.uchat-lead button.send:disabled{opacity:.6;cursor:default}.uchat-lead .note{margin:8px 0 0;font-size:11px;line-height:1.45}.uchat-lead .note.err{color:#B91C1C}.uchat-lead .note.ok{color:#047857}.uchat-lead .cancel{background:none;border:none;color:#64748B;font-size:11.5px;cursor:pointer;padding:6px 0 0;font-family:inherit;text-decoration:underline}";
  function init(){
    var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
    var btn=document.createElement('button');btn.className='uchat-btn';btn.setAttribute('aria-label','Chat with Unotag');
    btn.innerHTML='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>';
    var panel=document.createElement('div');panel.className='uchat-panel';
    panel.innerHTML='<div class="uchat-head"><span class="ttl">Unotag Assistant</span><select aria-label="Language"></select><button class="x" aria-label="Close">×</button></div><div class="uchat-body"></div><div class="uchat-quick"></div><form class="uchat-lead" novalidate><h4>Talk to our team</h4><p>Leave your work email and phone and we will get back to you, usually the same working day.</p><input class="uchat-hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true"/><input type="text" name="Company" placeholder="Company name" autocomplete="organization"/><input type="email" name="Email" placeholder="Work email*" autocomplete="email" required/><input type="tel" name="Phone" placeholder="Phone*" autocomplete="tel" required/><button class="send" type="submit">Request a callback</button><p class="note"></p><button class="cancel" type="button">Back to chat</button></form><div class="uchat-input"><input type="text" placeholder="Ask about pricing, demos, QR…"/><button class="go">Send</button></div>';
    document.body.appendChild(btn);document.body.appendChild(panel);
    var body=panel.querySelector('.uchat-body'),input=panel.querySelector('.uchat-input input'),send=panel.querySelector('.uchat-input .go'),quick=panel.querySelector('.uchat-quick');
    var langSel=panel.querySelector('.uchat-head select');
    var lead=panel.querySelector('.uchat-lead'),bar=panel.querySelector('.uchat-input'),
        note=lead.querySelector('.note'),leadBtn=lead.querySelector('button.send');
    // Same destination as the contact page form, so leads land in one inbox.
    var ENDPOINT='https://formsubmit.co/ajax/mohit@unomok.com', FBMAIL='support@unomok.com';
    var lang=LANGS[0],history=[],busy=false;
    var uid;try{uid=localStorage.getItem('uchat_uid');if(!uid){uid=Math.random().toString(36).slice(2,10);localStorage.setItem('uchat_uid',uid)}}catch(_){uid='anon'}
    LANGS.forEach(function(L,i){var o=document.createElement('option');o.value=i;o.textContent=L.l;langSel.appendChild(o)});

    function showLead(on){
      lead.classList.toggle('open',!!on);
      bar.style.display=on?'none':'flex';
      quick.style.display=on?'none':'flex';
      if(on){note.className='note';note.innerHTML='';lead.querySelector('[name=Email]').focus()}
    }
    lead.querySelector('.cancel').onclick=function(){showLead(false)};
    lead.addEventListener('submit',function(e){
      e.preventDefault();
      if(leadBtn.disabled) return;
      var email=lead.querySelector('[name=Email]'), phone=lead.querySelector('[name=Phone]');
      var okEmail=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim());
      var okPhone=(phone.value.replace(/\D/g,'').length>=8);
      email.setAttribute('aria-invalid',okEmail?'false':'true');
      phone.setAttribute('aria-invalid',okPhone?'false':'true');
      if(!okEmail||!okPhone){
        note.className='note err';
        note.textContent=!okEmail?'Please enter a valid work email.':'Please enter a valid phone number.';
        (!okEmail?email:phone).focus();return;
      }
      var payload={_subject:'New chat enquiry \u2014 unotags.com',_template:'table',_captcha:'false',
        'Submitted from':window.location.href,'Source':'Chat widget'};
      new FormData(lead).forEach(function(v,k){payload[k]=v});
      var label=leadBtn.textContent;
      leadBtn.disabled=true;leadBtn.textContent='Sending\u2026';
      note.className='note';note.textContent='';
      function fail(){
        leadBtn.disabled=false;leadBtn.textContent=label;
        note.className='note err';
        note.innerHTML='We could not send that automatically. Please email <a href="mailto:'+FBMAIL+'">'+FBMAIL+'</a> and we will pick it up straight away.';
      }
      fetch(ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
        body:JSON.stringify(payload)})
        .then(function(r){return r.json().catch(function(){return null})})
        .then(function(d){
          if(d&&(d.success===true||d.success==='true')){
            showLead(false);
            add('Thanks \u2014 we have your details and someone from the team will be in touch, usually the same working day.','bot');
          } else { fail(); }
        }).catch(fail);
    });

    function add(html,who){var m=document.createElement('div');m.className='uchat-msg '+who;m.innerHTML=html;body.appendChild(m);body.scrollTop=body.scrollHeight;return m}
    function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
    // Turn bare page paths / emails from the AI's plain-text reply into links.
    function linkify(s){
      return esc(s)
        .replace(/(^|[\s(।])(\/[a-z0-9\-\/]+\.html)/gi,function(_,p,path){return p+'<a href="'+path+'">'+path+'</a>'})
        .replace(/([a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,})/gi,'<a href="mailto:$1">$1</a>');
    }
    function setLang(i){
      lang=LANGS[i];
      quick.innerHTML='';
      lang.q.forEach(function(t,j){
        if(j===lang.q.length-1){var vb=document.createElement('button');vb.textContent=lang.vid;vb.onclick=function(){add(esc(lang.vid),'user');showVideos('')};quick.appendChild(vb)}
        var b=document.createElement('button');b.textContent=t;
        b.onclick=(j===lang.q.length-1)?function(){salesTap(t)}:function(){submit(t)};
        quick.appendChild(b);
      });
    }
    function greet(){var g=lang.g;add(linkify(g),'bot');history.push({role:'assistant',content:g})}
    function salesTap(label){
      add(esc(label),'user');
      setTimeout(function(){add("Happy to help \u2014 leave your work email and phone below and the team will call you back.",'bot');showLead(true)},300);
    }
    function kbAnswer(q){var hit=null;for(var i=0;i<KB.length;i++){if(KB[i].k.test(q)){hit=KB[i].a;break}}
      add(hit||FALLBACK,'bot');if(!hit)setTimeout(function(){showLead(true)},400)}
    function ask(q){
      busy=true;
      var t=add('<span></span><span></span><span></span>','bot typing');
      fetch(WORKER+'/unotags/bot',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({message:q,history:history.slice(-10),lang:lang.v,uid:uid,page:window.location.pathname})})
        .then(function(r){if(!r.ok)throw 0;return r.json()})
        .then(function(d){
          t.remove();busy=false;
          var reply=String(d&&d.reply||'').trim();
          if(!reply)throw 0;
          add(linkify(reply),'bot');
          history.push({role:'user',content:q},{role:'assistant',content:reply});
          if(history.length>20)history=history.slice(-20);
          if(d.lead)setTimeout(function(){showLead(true)},600);
        })
        .catch(function(){t.remove();busy=false;kbAnswer(q)});
    }
    // Videos play inside the chat: thumbnail first, the player loads on tap.
    function showVideos(q){
      var hit=VIDEOS.filter(function(v){return q&&v.k.test(q)});
      var list=hit.length?hit.concat(VIDEOS.filter(function(v){return hit.indexOf(v)<0})).slice(0,2):VIDEOS;
      var h='<div class="uchat-vt">Here '+(list.length>1?'are some short videos':'is a short video')+' \u2014 tap to play.</div>'+list.map(function(v){
        return '<button class="yt-lite uchat-vid" type="button" data-yt="'+v.id+'" aria-label="Play video: Unotag - '+v.t+'"><img src="https://i.ytimg.com/vi/'+v.id+'/hqdefault.jpg" alt="Unotag - '+v.t+'" loading="lazy"/><span class="yt-play">Play</span><span class="yt-time">'+v.d+'</span></button><div class="uchat-vcap">'+v.t+'</div>'}).join('')
        +'<div class="uchat-vt"><a href="/videos.html">All videos</a></div>';
      var m=add(h,'bot vids');
      history.push({role:'assistant',content:'[Shared product videos: '+list.map(function(v){return v.t}).join(', ')+']'});
      return m;
    }
    function submit(q){q=(q||input.value).trim();if(!q||busy)return;
      if(/^(talk to sales|contact)$/i.test(q)){salesTap(q);input.value='';return}
      add(esc(q),'user');input.value='';
      if(VIDEO_ASK.test(q)){showVideos(q);if(q.split(/\s+/).length<=6)return}
      ask(q)}

    langSel.onchange=function(){setLang(+langSel.value);greet()};
    setLang(0);
    send.onclick=function(){submit()};input.addEventListener('keydown',function(e){if(e.key==='Enter')submit()});
    btn.onclick=function(){panel.classList.toggle('open');showLead(false);if(panel.classList.contains('open')&&!body.children.length){greet();input.focus()}};
    panel.querySelector('.uchat-head .x').onclick=function(){panel.classList.remove('open')};
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
/* AEO: count Book a Call clicks in Vercel Analytics (needs custom events on the plan; harmless without) */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="contact.html"].btn');if(a&&window.va){window.va('event',{name:'Book a Call',data:{page:location.pathname}})}});
