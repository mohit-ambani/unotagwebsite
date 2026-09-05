// Shared helpers: scroll reveal.
(function(){
  function initReveal(){
    const els=document.querySelectorAll('.reveal');
    const io=new IntersectionObserver((entries)=>{
      entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})
    },{threshold:0.12});
    els.forEach(el=>io.observe(el));
  }
  document.addEventListener('DOMContentLoaded',initReveal);
})();

// Unotag assistant — AI voice + multilingual chat via the Sushma worker.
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
    {k:/contact|email|phone|reach|sales|talk|human|support/i,a:"You can reach the team at <a href='mailto:support@unomok.com'>support@unomok.com</a> or via the <a href='/contact.html'>contact page</a>. Offices in Bangalore, Mumbai and Delhi NCR."},
    {k:/industr|pharma|cosmetic|fmcg|apparel|automotive|cement|paint|agri|fertilizer/i,a:"We serve building materials, FMCG, electronics, automotive parts, pharmaceuticals, cosmetics, chemicals & fertilizers and apparel & hosiery. Browse the Industries menu, or email <a href='mailto:support@unomok.com'>support@unomok.com</a> with your category."}
  ];
  var FALLBACK="I may not have that answer here — please email <a href='mailto:support@unomok.com'>support@unomok.com</a> and the team will get back to you quickly.";
  // Languages: value sent to the worker, BCP-47 code for speech recognition,
  // native label, localized greeting (the discovery question), quick chips,
  // mic labels. The 5th chip always opens the lead form.
  var LANGS=[
    {v:'English',c:'en-IN',l:'English',
     g:"Namaste! I'm the Unotag assistant. What kind of loyalty program are you looking for — dealer schemes, retailer loyalty, or rewards for electricians and plumbers?",
     q:['Dealer schemes','Retailer loyalty','Electrician rewards','QR anti-counterfeit','Talk to sales'],mic:'Speak',lis:'Listening…'},
    {v:'Hindi',c:'hi-IN',l:'हिन्दी',
     g:"नमस्ते! मैं यूनोटैग असिस्टेंट हूं। आप किस तरह का लॉयल्टी प्रोग्राम ढूंढ रहे हैं — डीलर स्कीम, रिटेलर लॉयल्टी, या इलेक्ट्रीशियन-प्लंबर रिवॉर्ड?",
     q:['डीलर स्कीम','रिटेलर लॉयल्टी','इलेक्ट्रीशियन रिवॉर्ड','QR एंटी-काउंटरफिट','सेल्स से बात करें'],mic:'बोलिए',lis:'सुन रही हूं…'},
    {v:'Marathi',c:'mr-IN',l:'मराठी',
     g:"नमस्कार! मी युनोटॅग असिस्टंट. तुम्ही कोणत्या प्रकारचा लॉयल्टी प्रोग्राम शोधत आहात — डीलर स्कीम, रिटेलर लॉयल्टी, की इलेक्ट्रिशियन-प्लंबर रिवॉर्ड?",
     q:['डीलर स्कीम','रिटेलर लॉयल्टी','इलेक्ट्रिशियन रिवॉर्ड','QR अँटी-काउंटरफिट','सेल्सशी बोला'],mic:'बोला',lis:'ऐकत आहे…'},
    {v:'Gujarati',c:'gu-IN',l:'ગુજરાતી',
     g:"નમસ્તે! હું યુનોટેગ આસિસ્ટન્ટ છું. તમે કેવો લોયલ્ટી પ્રોગ્રામ શોધી રહ્યા છો — ડીલર સ્કીમ, રિટેલર લોયલ્ટી કે ઇલેક્ટ્રિશિયન-પ્લમ્બર રિવોર્ડ?",
     q:['ડીલર સ્કીમ','રિટેલર લોયલ્ટી','ઇલેક્ટ્રિશિયન રિવોર્ડ','QR એન્ટી-કાઉન્ટરફિટ','સેલ્સ સાથે વાત કરો'],mic:'બોલો',lis:'સાંભળી રહી છું…'},
    {v:'Bengali',c:'bn-IN',l:'বাংলা',
     g:"নমস্কার! আমি ইউনোট্যাগ অ্যাসিস্ট্যান্ট। আপনি কী ধরনের লয়্যালটি প্রোগ্রাম খুঁজছেন — ডিলার স্কিম, রিটেলার লয়্যালটি, না ইলেকট্রিশিয়ান-প্লাম্বার রিওয়ার্ড?",
     q:['ডিলার স্কিম','রিটেলার লয়্যালটি','ইলেকট্রিশিয়ান রিওয়ার্ড','QR নকল-রোধ','সেলসের সাথে কথা বলুন'],mic:'বলুন',lis:'শুনছি…'},
    {v:'Tamil',c:'ta-IN',l:'தமிழ்',
     g:"வணக்கம்! நான் யுனோடேக் உதவியாளர். நீங்கள் எந்த வகையான லாயல்டி புரோகிராம் தேடுகிறீர்கள் — டீலர் ஸ்கீம், ரீடெய்லர் லாயல்டி, அல்லது எலக்ட்ரீஷியன்-பிளம்பர் ரிவார்டு?",
     q:['டீலர் ஸ்கீம்','ரீடெய்லர் லாயல்டி','எலக்ட்ரீஷியன் ரிவார்டு','QR போலி-தடுப்பு','சேல்ஸுடன் பேச'],mic:'பேசுங்கள்',lis:'கேட்கிறேன்…'},
    {v:'Telugu',c:'te-IN',l:'తెలుగు',
     g:"నమస్తే! నేను యునోటాగ్ అసిస్టెంట్. మీరు ఎలాంటి లాయల్టీ ప్రోగ్రామ్ కోసం చూస్తున్నారు — డీలర్ స్కీమ్, రిటైలర్ లాయల్టీ, లేదా ఎలక్ట్రీషియన్-ప్లంబర్ రివార్డ్స్?",
     q:['డీలర్ స్కీమ్','రిటైలర్ లాయల్టీ','ఎలక్ట్రీషియన్ రివార్డ్స్','QR యాంటీ-కౌంటర్‌ఫిట్','సేల్స్‌తో మాట్లాడండి'],mic:'మాట్లాడండి',lis:'వింటున్నాను…'},
    {v:'Kannada',c:'kn-IN',l:'ಕನ್ನಡ',
     g:"ನಮಸ್ತೆ! ನಾನು ಯುನೋಟ್ಯಾಗ್ ಅಸಿಸ್ಟೆಂಟ್. ನೀವು ಯಾವ ರೀತಿಯ ಲಾಯಲ್ಟಿ ಪ್ರೋಗ್ರಾಂ ಹುಡುಕುತ್ತಿದ್ದೀರಿ — ಡೀಲರ್ ಸ್ಕೀಮ್, ರಿಟೇಲರ್ ಲಾಯಲ್ಟಿ, ಅಥವಾ ಎಲೆಕ್ಟ್ರಿಷಿಯನ್-ಪ್ಲಂಬರ್ ರಿವಾರ್ಡ್?",
     q:['ಡೀಲರ್ ಸ್ಕೀಮ್','ರಿಟೇಲರ್ ಲಾಯಲ್ಟಿ','ಎಲೆಕ್ಟ್ರಿಷಿಯನ್ ರಿವಾರ್ಡ್','QR ನಕಲಿ-ತಡೆ','ಸೇಲ್ಸ್ ಜೊತೆ ಮಾತನಾಡಿ'],mic:'ಮಾತನಾಡಿ',lis:'ಕೇಳುತ್ತಿದ್ದೇನೆ…'},
    {v:'Malayalam',c:'ml-IN',l:'മലയാളം',
     g:"നമസ്തേ! ഞാൻ യുനോടാഗ് അസിസ്റ്റന്റ്. ഏത് തരം ലോയൽറ്റി പ്രോഗ്രാം ആണ് നിങ്ങൾ തിരയുന്നത് — ഡീലർ സ്കീം, റീട്ടെയ്‌ലർ ലോയൽറ്റി, അതോ ഇലക്ട്രീഷ്യൻ-പ്ലംബർ റിവാർഡോ?",
     q:['ഡീലർ സ്കീം','റീട്ടെയ്‌ലർ ലോയൽറ്റി','ഇലക്ട്രീഷ്യൻ റിവാർഡ്','QR വ്യാജ-തടയൽ','സെയിൽസുമായി സംസാരിക്കൂ'],mic:'സംസാരിക്കൂ',lis:'കേൾക്കുന്നു…'},
    {v:'Punjabi',c:'pa-IN',l:'ਪੰਜਾਬੀ',
     g:"ਸਤ ਸ੍ਰੀ ਅਕਾਲ! ਮੈਂ ਯੂਨੋਟੈਗ ਅਸਿਸਟੈਂਟ ਹਾਂ। ਤੁਸੀਂ ਕਿਸ ਤਰ੍ਹਾਂ ਦਾ ਲਾਇਲਟੀ ਪ੍ਰੋਗਰਾਮ ਲੱਭ ਰਹੇ ਹੋ — ਡੀਲਰ ਸਕੀਮ, ਰਿਟੇਲਰ ਲਾਇਲਟੀ, ਜਾਂ ਇਲੈਕਟ੍ਰੀਸ਼ੀਅਨ-ਪਲੰਬਰ ਰਿਵਾਰਡ?",
     q:['ਡੀਲਰ ਸਕੀਮ','ਰਿਟੇਲਰ ਲਾਇਲਟੀ','ਇਲੈਕਟ੍ਰੀਸ਼ੀਅਨ ਰਿਵਾਰਡ','QR ਐਂਟੀ-ਕਾਊਂਟਰਫਿਟ','ਸੇਲਜ਼ ਨਾਲ ਗੱਲ ਕਰੋ'],mic:'ਬੋਲੋ',lis:'ਸੁਣ ਰਹੀ ਹਾਂ…'}
  ];
  var css=".uchat-btn{position:fixed;bottom:24px;right:24px;width:56px;height:56px;border-radius:50%;background:#1E40AF;color:#fff;border:none;cursor:pointer;box-shadow:0 8px 24px rgba(15,23,42,.3);z-index:9999;display:flex;align-items:center;justify-content:center;transition:.2s}.uchat-btn:hover{transform:scale(1.06)}.uchat-panel{position:fixed;bottom:92px;right:24px;width:340px;max-width:calc(100vw - 32px);height:480px;background:#fff;border:1px solid #E2E8F0;border-radius:16px;box-shadow:0 24px 64px rgba(15,23,42,.25);z-index:9999;display:none;flex-direction:column;overflow:hidden;font-family:'Plus Jakarta Sans',sans-serif}.uchat-panel.open{display:flex}.uchat-head{background:#0F172A;color:#fff;padding:12px 14px;font-weight:700;font-size:14px;display:flex;align-items:center;gap:8px}.uchat-head .ttl{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.uchat-head select{background:#1E293B;color:#E2E8F0;border:1px solid #334155;border-radius:8px;font-size:11.5px;padding:4px 6px;font-family:inherit;max-width:96px;outline:none;cursor:pointer}.uchat-head .vtog{background:#1E293B;color:#E2E8F0;border:1px solid #334155;border-radius:8px;font-size:11px;padding:4px 8px;cursor:pointer;font-family:inherit;white-space:nowrap}.uchat-head .vtog.off{color:#64748B}.uchat-head .x{background:none;border:none;color:#94A3B8;cursor:pointer;font-size:18px;line-height:1;padding:0 2px}.uchat-body{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}.uchat-msg{max-width:85%;padding:10px 14px;border-radius:12px;font-size:13px;line-height:1.5}.uchat-msg.bot{background:#F1F5F9;color:#0F172A;align-self:flex-start;border-bottom-left-radius:4px}.uchat-msg.user{background:#1E40AF;color:#fff;align-self:flex-end;border-bottom-right-radius:4px}.uchat-msg a{color:#2563EB;font-weight:600}.uchat-msg.bot a{text-decoration:underline}.uchat-msg.typing span{display:inline-block;width:5px;height:5px;margin:0 1.5px;border-radius:50%;background:#94A3B8;animation:uchatb 1s infinite}.uchat-msg.typing span:nth-child(2){animation-delay:.15s}.uchat-msg.typing span:nth-child(3){animation-delay:.3s}@keyframes uchatb{0%,60%,100%{opacity:.3}30%{opacity:1}}.uchat-quick{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 8px}.uchat-quick button{border:1px solid #CBD5E1;background:#fff;border-radius:999px;padding:6px 12px;font-size:12px;cursor:pointer;color:#1E40AF;font-weight:600;font-family:inherit}.uchat-quick button:hover{background:#EFF6FF}.uchat-input{display:flex;border-top:1px solid #E2E8F0;align-items:stretch}.uchat-input input{flex:1;min-width:0;border:none;padding:12px 14px;font-size:13px;outline:none;font-family:inherit}.uchat-input .mic{border:none;background:#fff;color:#1E40AF;padding:0 10px;cursor:pointer;font-weight:700;font-size:12px;font-family:inherit;border-left:1px solid #E2E8F0;white-space:nowrap}.uchat-input .mic.listening{background:#FEF2F2;color:#B91C1C}.uchat-input .go{border:none;background:#1E40AF;color:#fff;padding:0 16px;cursor:pointer;font-weight:700;font-size:13px;font-family:inherit}.uchat-lead{border-top:1px solid #E2E8F0;padding:12px 14px;background:#F8FAFC;display:none}.uchat-lead.open{display:block}.uchat-lead h4{margin:0 0 3px;font-size:13px;color:#0F172A;font-weight:800}.uchat-lead p{margin:0 0 10px;font-size:11.5px;color:#64748B;line-height:1.45}.uchat-lead input{width:100%;border:1px solid #CBD5E1;border-radius:9px;padding:9px 11px;font-size:12.5px;font-family:inherit;margin-bottom:7px;outline:none;background:#fff;color:#0F172A}.uchat-lead input:focus{border-color:#1E40AF;box-shadow:0 0 0 3px rgba(30,64,175,.12)}.uchat-lead input[aria-invalid='true']{border-color:#DC2626;background:#FEF2F2}.uchat-lead .uchat-hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}.uchat-lead button.send{width:100%;border:none;background:#1E40AF;color:#fff;border-radius:9px;padding:10px;font-size:12.5px;font-weight:700;cursor:pointer;font-family:inherit}.uchat-lead button.send:disabled{opacity:.6;cursor:default}.uchat-lead .note{margin:8px 0 0;font-size:11px;line-height:1.45}.uchat-lead .note.err{color:#B91C1C}.uchat-lead .note.ok{color:#047857}.uchat-lead .cancel{background:none;border:none;color:#64748B;font-size:11.5px;cursor:pointer;padding:6px 0 0;font-family:inherit;text-decoration:underline}";
  function init(){
    var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
    var btn=document.createElement('button');btn.className='uchat-btn';btn.setAttribute('aria-label','Chat with Unotag');
    btn.innerHTML='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>';
    var panel=document.createElement('div');panel.className='uchat-panel';
    panel.innerHTML='<div class="uchat-head"><span class="ttl">Unotag Assistant</span><select aria-label="Language"></select><button class="vtog" type="button">Voice on</button><button class="x" aria-label="Close">×</button></div><div class="uchat-body"></div><div class="uchat-quick"></div><form class="uchat-lead" novalidate><h4>Talk to our team</h4><p>Leave your work email and phone and we will get back to you, usually the same working day.</p><input class="uchat-hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true"/><input type="text" name="Company" placeholder="Company name" autocomplete="organization"/><input type="email" name="Email" placeholder="Work email*" autocomplete="email" required/><input type="tel" name="Phone" placeholder="Phone*" autocomplete="tel" required/><button class="send" type="submit">Request a callback</button><p class="note"></p><button class="cancel" type="button">Back to chat</button></form><div class="uchat-input"><input type="text" placeholder="Ask about pricing, demos, QR…"/><button class="mic" type="button" style="display:none"></button><button class="go">Send</button></div>';
    document.body.appendChild(btn);document.body.appendChild(panel);
    var body=panel.querySelector('.uchat-body'),input=panel.querySelector('.uchat-input input'),send=panel.querySelector('.uchat-input .go'),quick=panel.querySelector('.uchat-quick');
    var langSel=panel.querySelector('.uchat-head select'),vtog=panel.querySelector('.vtog'),mic=panel.querySelector('.uchat-input .mic');
    var lead=panel.querySelector('.uchat-lead'),bar=panel.querySelector('.uchat-input'),
        note=lead.querySelector('.note'),leadBtn=lead.querySelector('button.send');
    // Same destination as the contact page form, so leads land in one inbox.
    var ENDPOINT='https://formsubmit.co/ajax/mohit@unomok.com', FBMAIL='support@unomok.com';
    var lang=LANGS[0],history=[],voiceOn=true,audio=null,busy=false;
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
    // What the voice reads: the reply minus paths/emails/URLs.
    function speakable(s){
      return s.replace(/\/[a-z0-9\-\/]+\.html/gi,'').replace(/[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/gi,'')
        .replace(/https?:\/\/\S+/gi,'').replace(/\s{2,}/g,' ').trim();
    }
    function speak(text){
      if(!voiceOn)return;
      text=speakable(text).slice(0,400);
      if(!text)return;
      if(audio){try{audio.pause()}catch(_){}audio=null}
      fetch(WORKER+'/sushma/tts',{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({text:text,voice:'marin',format:'wav',instructions:'Speak warmly and clearly as a female Indian sales assistant, in '+lang.v+'.'})})
        .then(function(r){if(!r.ok)throw 0;return r.blob()})
        .then(function(b){audio=new Audio(URL.createObjectURL(b));audio.play().catch(function(){})})
        .catch(function(){});
    }
    function setLang(i){
      lang=LANGS[i];
      quick.innerHTML='';
      lang.q.forEach(function(t,j){
        var b=document.createElement('button');b.textContent=t;
        b.onclick=(j===lang.q.length-1)?function(){salesTap(t)}:function(){submit(t)};
        quick.appendChild(b);
      });
      mic.textContent=lang.mic;
      if(rec)rec.lang=lang.c;
    }
    function greet(){var g=lang.g;add(linkify(g),'bot');history.push({role:'assistant',content:g});speak(g)}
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
          speak(reply);
          if(d.lead)setTimeout(function(){showLead(true)},600);
        })
        .catch(function(){t.remove();busy=false;kbAnswer(q)});
    }
    function submit(q){q=(q||input.value).trim();if(!q||busy)return;
      if(/^(talk to sales|contact)$/i.test(q)){salesTap(q);input.value='';return}
      add(esc(q),'user');input.value='';ask(q)}

    // Voice input — browser speech recognition (Chrome/Edge/Safari). Hidden
    // where unsupported; the widget stays fully usable by typing.
    var SR=window.SpeechRecognition||window.webkitSpeechRecognition,rec=null;
    if(SR){
      rec=new SR();rec.continuous=false;rec.interimResults=false;rec.maxAlternatives=1;
      mic.style.display='block';
      rec.onresult=function(e){var t=e.results[0][0].transcript;input.value=t;submit(t)};
      rec.onend=function(){mic.classList.remove('listening');mic.textContent=lang.mic};
      rec.onerror=function(){mic.classList.remove('listening');mic.textContent=lang.mic};
      mic.onclick=function(){
        if(mic.classList.contains('listening')){try{rec.stop()}catch(_){}return}
        if(audio){try{audio.pause()}catch(_){}}
        rec.lang=lang.c;
        try{rec.start();mic.classList.add('listening');mic.textContent=lang.lis}catch(_){}
      };
    }
    vtog.onclick=function(){
      voiceOn=!voiceOn;
      vtog.textContent=voiceOn?'Voice on':'Voice off';
      vtog.classList.toggle('off',!voiceOn);
      if(!voiceOn&&audio){try{audio.pause()}catch(_){}audio=null}
    };
    langSel.onchange=function(){setLang(+langSel.value);greet()};
    setLang(0);
    send.onclick=function(){submit()};input.addEventListener('keydown',function(e){if(e.key==='Enter')submit()});
    btn.onclick=function(){panel.classList.toggle('open');showLead(false);if(panel.classList.contains('open')&&!body.children.length){greet();input.focus()}};
    panel.querySelector('.uchat-head .x').onclick=function(){panel.classList.remove('open');if(audio){try{audio.pause()}catch(_){}}};
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
