// Scheme Ideas Generator — industry × audience × goal recommendation engine
(function(){
  var IND = {
    "building-materials": {label:"Building Materials (cement, paints, tiles, plywood)", unit:"bag / can / sheet", influencer:"masons, painters, plumbers, carpenters", season:"pre-Diwali repaint & construction season", counter:"hardware & paint counters"},
    "fmcg": {label:"FMCG (food, personal care, home care)", unit:"pack / case", influencer:"kirana owners & salesmen", season:"Diwali & regional festival baskets", counter:"kirana & general trade counters"},
    "electronics": {label:"Electronics & Electricals (appliances, wires, lighting)", unit:"unit / coil / carton", influencer:"electricians & technicians", season:"festive appliance season (Oct–Nov)", counter:"electrical & appliance counters"},
    "automotive": {label:"Automotive Parts (lubricants, batteries, spares)", unit:"pack / battery / part", influencer:"mechanics & garages", season:"monsoon service & festive travel season", counter:"spares counters"},
    "pharmaceuticals": {label:"Pharmaceuticals & OTC", unit:"strip / pack", influencer:"chemist counters", season:"seasonal illness peaks & monsoon", counter:"chemists & pharmacies"},
    "cosmetics": {label:"Cosmetics & Personal Care", unit:"unit / pack", influencer:"salons & beauty advisors", season:"wedding & festive season", counter:"beauty counters & general trade"},
    "chemicals-fertilizers": {label:"Agri Inputs (fertilizers, pesticides, seeds)", unit:"bag / bottle", influencer:"agro-dealers & spray operators", season:"kharif & rabi sowing windows", counter:"krishi kendras & agro-dealers"},
    "apparel-hosiery": {label:"Apparel & Hosiery", unit:"piece / box", influencer:"MBO counter staff", season:"EOSS & wedding/festive stocking", counter:"multi-brand outlets"}
  };
  var AUD = {
    retailer: {label:"Retailers / Counters", redemptions:[
      ["Instant UPI cash","The default — credited within 8 seconds of a verified invoice or scan. Highest perceived value per rupee."],
      ["Brand vouchers","Amazon, Flipkart, fuel and recharge vouchers — good for mid-size monthly redemptions."],
      ["Business assets","Signage, racks, display units, weighing scales — builds in-store presence while rewarding."],
      ["Digital gold","Strong festive resonance; lets small balances accumulate into something meaningful."],
      ["Family experiences","Top-slab rewards — appliance gifts, family outings, pilgrimage packages."]]},
    dealer: {label:"Dealers / Stockists", redemptions:[
      ["Credit notes","Clean GST treatment for large structured payouts — the settlement backbone."],
      ["Instant UPI for micro-wins","Small instant payouts on monthly micro-slabs keep daily engagement alive."],
      ["Gold coins","The classic dealer quarterly reward — tangible, giftable, status-loaded."],
      ["Travel & club tiers","Annual platinum-club trips and factory visits build emotional switching cost."],
      ["Business support","Billing software, delivery-vehicle subsidies, shop-branding makeovers."]]},
    distributor: {label:"Distributors / Super-stockists", redemptions:[
      ["Credit notes","Primary settlement instrument, auto-issued on verified achievement."],
      ["Settlement-speed boosts","Clean claims earn 48-hour settlement — speed itself is a reward."],
      ["Foreign trips","The aspirational annual tier for top-performing territories."],
      ["Infrastructure subsidies","Warehouse racking, delivery vans, DMS hardware co-funding."],
      ["Recognition councils","Advisory-council seats and public leaderboard honours."]]},
    influencer: {label:"Trade Influencers (masons, electricians, mechanics…)", redemptions:[
      ["Instant UPI cash","Non-negotiable for daily-wage psychology — pay per scan in seconds, never monthly."],
      ["Mobile recharge","One-tap redemption that works for every user on every phone."],
      ["Tool kits","Trade-specific kits (trowels, testers, wrenches) at point milestones — used daily, branded forever."],
      ["Accident insurance","Tier-unlocked cover resonates deeply in physical trades; builds genuine gratitude."],
      ["Digital gold & festive hampers","Accumulation options plus family-addressed festive gifting."]]},
    field: {label:"Field Force / Promoters", redemptions:[
      ["Weekly UPI incentives","Verified-sales incentives paid weekly — short feedback loops drive daily behaviour."],
      ["Leaderboard bonuses","Top-decile weekly bonuses with public recognition in team groups."],
      ["Skill certifications","Paid training credentials that raise their market value — retention through growth."],
      ["Gadget milestones","Phones, earbuds and smartwatches at quarterly achievement tiers."],
      ["Family health cover","Quarterly-qualification health top-ups — the benefit families notice."]]}
  };
  var GOALS = {
    volume: "Grow sales volume",
    launch: "Launch a new product",
    premium: "Shift mix to premium SKUs",
    festive: "Win the festive season",
    counterfeit: "Fight counterfeits / build trust",
    coverage: "Expand outlet / network coverage",
    data: "Capture secondary-sales data"
  };

  function schemes(ind, aud, goal){
    var I = IND[ind], list = [];
    var u = I.unit, inf = I.influencer, cnt = I.counter;
    function add(tag, t, d){ list.push({tag:tag, t:t, d:d}); }
    // audience base schemes
    if(aud==="retailer"){
      add("Slab scheme","Monthly purchase slabs","Three slabs (e.g. ₹25k / ₹50k / ₹1L monthly billing) with escalating point rates. Live slab progress visible on WhatsApp keeps the counter chasing the next tier.");
      add("Engagement","Display & visibility contest","Photo-verified shelf displays at "+cnt+", scored by AI for prominence. Monthly winners per territory announced in WhatsApp broadcasts.");
      add("Earning","Invoice + QR dual earning","Points on OCR-verified invoice uploads plus bonus points per "+u+" QR scan — runs even where distributor data is unavailable.");
    } else if(aud==="dealer"){
      add("Slab scheme","Quarterly volume slabs + growth bonus","80/100/120% target slabs with an extra growth kicker over same-quarter-last-year. Projected payout shown daily — transparency is the retention feature.");
      add("Mix","Range-selling bonus","Higher payout rate when the dealer bills ≥N distinct SKU lines per month — fights the single-hero-SKU book.");
      add("Loyalty","Platinum dealer club","Annual tier with factory visits, family gifting and council membership — emotional switching costs on top of commercial ones.");
    } else if(aud==="distributor"){
      add("Verification","Secondary-verified slabs","Payouts computed on scan-verified sell-through (via "+inf+" and retailer scans), not primary billing — rewards market-building, not warehouse stuffing.");
      add("Coverage","Active-outlet bonus","Per-territory bounty on outlets billed ≥2x/month plus new-outlet activation rewards with geo-verified first orders.");
      add("Service","Fill-rate SLA rewards","Settlement-speed boosts and bonus points for hitting retailer order fill-rate and delivery-time SLAs.");
    } else if(aud==="influencer"){
      add("Scan rewards","Per-"+u.split(" / ")[0]+" QR rewards","Instant UPI per verified scan, calibrated by SKU value. Tiers (silver→platinum) unlock 1.5–2x rates for "+inf+".");
      add("Engagement","Meets & melas with QR check-in","Monthly meets with demos and recognition; attendance feeds the same loyalty profile and unlocks bonus windows.");
      add("Anti-gaming","Site-bundle bonuses","Extra rewards when multiple SKUs are scanned at one geo-site — verifies genuine usage and lifts system selling.");
    } else {
      add("Incentive","Verified-sales weekly incentives","Daily sales logged in 30 seconds on WhatsApp, verified against scans/billing, paid every Friday via UPI.");
      add("Contest","Territory leaderboard sprints","2–3 week sprints with live leaderboards and top-decile bonuses — short enough to stay hot.");
      add("Quality","AI shelf-audit scoring","Photo-AI scores planogram compliance and share-of-shelf; consistent scores feed a quality multiplier on incentives.");
    }
    // goal modifiers
    if(goal==="launch") add("Launch","First-mover launch bounty","2–3x points on the new SKU for the first 60 days plus a first-N-scans bonus per territory. Pair with 60-second vernacular launch training and a quiz-to-unlock bonus.");
    if(goal==="premium") add("Mix shift","Premium multiplier scheme","2x points on premium lines vs 1x economy — multiplier schemes shift mix more reliably than absolute targets. Add upgrade-streak bonuses for consecutive premium periods.");
    if(goal==="festive") add("Festive","Countdown multiplier + mega draw","Escalating rates over the 3 weeks before "+I.season+", a festival mega-draw (bike/car) per zone, and family-addressed hampers for top performers.");
    if(goal==="counterfeit") add("Trust","Genuine-scan rewards","Reward every authenticity scan; duplicate/invalid codes alert enforcement automatically. Publicise busts — visible policing builds trade confidence in your product.");
    if(goal==="coverage") add("Coverage","New-outlet activation bounty","Geo-verified first-order rewards for adding fresh outlets, with a 90-day nurture multiplier so new outlets stick.");
    if(goal==="data") add("Data","Scan-to-see incentive","Pay a small premium on every verified scan event — the reward IS the data acquisition cost; within two quarters you have an outlet-level secondary-sales map.");
    if(goal==="volume") add("Volume","Streak & sprint combo","Monthly consistency streaks (active every month) layered with quarter-end 2-week sprints — habit plus burst without quarter-end dumping.");
    return list;
  }

  function promo(ind, aud){
    var I = IND[ind];
    var steps = [
      ["Brief the channel first","Launch top-down: distributor/dealer briefing 2 weeks before go-live so the trade hears it from their supplier, not a poster."],
      ["WhatsApp launch broadcast","Vernacular launch message with a 30-second explainer video and one-tap enrolment — no app, no form."],
      ["Point-of-sale visibility","Posters, danglers and QR standees at "+I.counter+" — the enrolment QR should be visible where the buying decision happens."],
      ["Field-team activation week","Every rep enrols 10 members/day in week one with on-the-spot first-scan demos; first-scan bonus makes the demo land."],
      ["Weekly engagement rhythm","Leaderboards, slab-progress nudges and scheme reminders every Monday; winners announced every Friday — rhythm beats reach."],
      ["Mid-scheme booster","A surprise 48-hour double-points window mid-period re-activates the dormant tail."]
    ];
    if(aud==="influencer") steps.splice(3,0,["Meets & melas","Kick off with territory meets — food, demos, live first scans and instant payouts on stage. Nothing converts "+I.influencer+" like seeing money arrive live."]);
    return steps;
  }

  var $ = function(id){ return document.getElementById(id); };
  function fill(sel, obj, labelKey){
    Object.keys(obj).forEach(function(k){
      var o = document.createElement('option'); o.value = k;
      o.textContent = labelKey ? obj[k][labelKey] : obj[k];
      sel.appendChild(o);
    });
  }
  function render(){
    var ind = $('t-ind').value, aud = $('t-aud').value, goal = $('t-goal').value;
    var S = schemes(ind, aud, goal), R = AUD[aud].redemptions, P = promo(ind, aud);
    var h = '<span class="eyebrow">Scheme ideas</span><h2 class="mt-16" style="font-size:26px">Schemes for '+AUD[aud].label.toLowerCase()+' in '+IND[ind].label.split(' (')[0].toLowerCase()+'</h2><div class="grid-3 mt-24" style="display:grid;grid-template-columns:repeat(2,1fr);gap:16px">';
    S.forEach(function(s){ h += '<div class="idea-card"><span class="pill">'+s.tag+'</span><h4>'+s.t+'</h4><p>'+s.d+'</p></div>'; });
    h += '</div><span class="eyebrow mt-48" style="display:inline-flex;margin-top:48px">Redemption mix</span><h2 class="mt-16" style="font-size:26px">Rewards this audience responds to</h2><div class="mt-24" style="display:grid;grid-template-columns:repeat(2,1fr);gap:16px">';
    R.forEach(function(r){ h += '<div class="idea-card"><h4>'+r[0]+'</h4><p>'+r[1]+'</p></div>'; });
    h += '</div><span class="eyebrow" style="display:inline-flex;margin-top:48px">Promotion plan</span><h2 class="mt-16" style="font-size:26px">How to promote the scheme</h2><div class="mt-24">';
    P.forEach(function(p, i){ h += '<div class="promo-step"><div class="promo-num">'+(i+1)+'</div><div><h4 style="font-size:15px">'+p[0]+'</h4><p style="font-size:13.5px;color:var(--text-3);margin-top:4px;line-height:1.55">'+p[1]+'</p></div></div>'; });
    h += '</div>';
    $('t-out').innerHTML = h;
    if(window.innerWidth < 800){
      $('t-out').querySelectorAll('[style*="repeat(2,1fr)"]').forEach(function(el){ el.style.gridTemplateColumns = '1fr'; });
    }
  }
  fill($('t-ind'), IND, 'label'); fill($('t-aud'), AUD, 'label'); fill($('t-goal'), GOALS, null);
  ['t-ind','t-aud','t-goal'].forEach(function(id){ $(id).addEventListener('change', render); });
  render();
})();
