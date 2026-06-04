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

// Unotag assistant — lightweight FAQ chatbot
(function(){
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
  var QUICK=["Pricing","Book a demo","QR & anti-counterfeit","Retailer loyalty","Contact"];
  var css=".uchat-btn{position:fixed;bottom:24px;right:24px;width:56px;height:56px;border-radius:50%;background:#1E40AF;color:#fff;border:none;cursor:pointer;box-shadow:0 8px 24px rgba(15,23,42,.3);z-index:9999;display:flex;align-items:center;justify-content:center;transition:.2s}.uchat-btn:hover{transform:scale(1.06)}.uchat-panel{position:fixed;bottom:92px;right:24px;width:340px;max-width:calc(100vw - 32px);height:440px;background:#fff;border:1px solid #E2E8F0;border-radius:16px;box-shadow:0 24px 64px rgba(15,23,42,.25);z-index:9999;display:none;flex-direction:column;overflow:hidden;font-family:'Plus Jakarta Sans',sans-serif}.uchat-panel.open{display:flex}.uchat-head{background:#0F172A;color:#fff;padding:14px 18px;font-weight:700;font-size:14px;display:flex;justify-content:space-between;align-items:center}.uchat-head button{background:none;border:none;color:#94A3B8;cursor:pointer;font-size:18px;line-height:1}.uchat-body{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}.uchat-msg{max-width:85%;padding:10px 14px;border-radius:12px;font-size:13px;line-height:1.5}.uchat-msg.bot{background:#F1F5F9;color:#0F172A;align-self:flex-start;border-bottom-left-radius:4px}.uchat-msg.user{background:#1E40AF;color:#fff;align-self:flex-end;border-bottom-right-radius:4px}.uchat-msg a{color:#2563EB;font-weight:600}.uchat-msg.bot a{text-decoration:underline}.uchat-quick{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 8px}.uchat-quick button{border:1px solid #CBD5E1;background:#fff;border-radius:999px;padding:6px 12px;font-size:12px;cursor:pointer;color:#1E40AF;font-weight:600}.uchat-quick button:hover{background:#EFF6FF}.uchat-input{display:flex;border-top:1px solid #E2E8F0}.uchat-input input{flex:1;border:none;padding:12px 14px;font-size:13px;outline:none;font-family:inherit}.uchat-input button{border:none;background:#1E40AF;color:#fff;padding:0 18px;cursor:pointer;font-weight:700;font-size:13px}";
  function init(){
    var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
    var btn=document.createElement('button');btn.className='uchat-btn';btn.setAttribute('aria-label','Chat with Unotag');
    btn.innerHTML='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>';
    var panel=document.createElement('div');panel.className='uchat-panel';
    panel.innerHTML='<div class="uchat-head"><span>Unotag Assistant</span><button aria-label="Close">×</button></div><div class="uchat-body"></div><div class="uchat-quick"></div><div class="uchat-input"><input type="text" placeholder="Ask about pricing, demos, QR…"/><button>Send</button></div>';
    document.body.appendChild(btn);document.body.appendChild(panel);
    var body=panel.querySelector('.uchat-body'),input=panel.querySelector('input'),send=panel.querySelector('.uchat-input button'),quick=panel.querySelector('.uchat-quick');
    function add(html,who){var m=document.createElement('div');m.className='uchat-msg '+who;m.innerHTML=html;body.appendChild(m);body.scrollTop=body.scrollHeight}
    function answer(q){var hit=null;for(var i=0;i<KB.length;i++){if(KB[i].k.test(q)){hit=KB[i].a;break}}setTimeout(function(){add(hit||FALLBACK,'bot')},350)}
    function submit(q){q=(q||input.value).trim();if(!q)return;add(q.replace(/</g,'&lt;'),'user');input.value='';answer(q)}
    QUICK.forEach(function(t){var b=document.createElement('button');b.textContent=t;b.onclick=function(){submit(t)};quick.appendChild(b)});
    send.onclick=function(){submit()};input.addEventListener('keydown',function(e){if(e.key==='Enter')submit()});
    btn.onclick=function(){panel.classList.toggle('open');if(panel.classList.contains('open')&&!body.children.length){add("Hi! I'm the Unotag assistant. Ask me about loyalty programs, pricing or demos — or email <a href='mailto:support@unomok.com'>support@unomok.com</a> anytime.",'bot');input.focus()}};
    panel.querySelector('.uchat-head button').onclick=function(){panel.classList.remove('open')};
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
