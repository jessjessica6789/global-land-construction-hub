#!/usr/bin/env python3
"""Offline static-site builder: data.csv -> dist/  (standard library only).
Env options: MAX_PAGES=5000 (limit routes), DATA_UPDATED=YYYY-MM-DD (real date of your rates)."""
import csv, json, os, html, re, hashlib, random, math, datetime

SITE = "https://global-land-construction-hub.onrender.com"
NAME = "Global & India Land Area, Stamp Duty & House Construction Cost Calculator Hub (2026)"
WA, COUPON = "919827060887", "VIP2026BUILD"
SISTERS = ["nayagarh-fast-leads-hub", "daspalla-fast-leads-hub", "global-courier-pin-hub",
           "global-bank-ifsc-emi-hub", "global-phone-hardware-test-hub", "global-rto-onroad-tax-hub"]
OUT = "dist"
TODAY = datetime.date.today()
UPDATED = os.environ.get("DATA_UPDATED") or TODAY.isoformat()
UPD = datetime.date.fromisoformat(UPDATED)
NICE = "%d %s" % (UPD.day, UPD.strftime("%B %Y"))
MONTH = UPD.strftime("%B %Y")
RESERVED = {"city", "pincode", "all-guides", "assets", "index"}
E = lambda s: html.escape(str(s or ""), quote=True)

def slugify(s):
    s = re.sub(r"[^\w]+", "-", str(s or "").lower()).strip("-_")
    return s[:90] or "x" + hashlib.md5(str(s).encode()).hexdigest()[:8]

def num(s, default=0.0):
    m = re.search(r"\d+(?:\.\d+)?", str(s or "").replace(",", ""))
    return float(m.group()) if m else default

def inr(n):
    s = str(int(round(n)))
    head, tail = s[:-3], s[-3:]
    head = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head)
    return "₹" + (head + "," if head else "") + tail

def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

def url(path):
    return SITE + "/" + path

def link(path, text):
    return '<a href="/%s">%s</a>' % (E(path), E(text))

CSS = """
:root{--bg:#f7faf8;--card:#fff;--ink:#13261b;--mute:#56685d;--line:#d5e2d9;--go:#16a34a;color-scheme:light}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0e1712;--card:#15231b;--ink:#e8f3ec;--mute:#9db3a5;--line:#2a3d31;color-scheme:dark}}
:root[data-theme=dark]{--bg:#0e1712;--card:#15231b;--ink:#e8f3ec;--mute:#9db3a5;--line:#2a3d31;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,sans-serif;padding-bottom:76px}
main,header,footer{max-width:760px;margin:auto;padding:12px 14px}a{color:var(--go)}h1{font-size:1.5rem;line-height:1.25}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin:14px 0}.answer{border-left:5px solid var(--go)}
input,select{width:100%;padding:10px;margin:4px 0 10px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--ink);font:inherit}
input[type=checkbox]{width:auto}output{display:block;white-space:pre-line;font-weight:600}
button,.btn{display:inline-block;background:var(--go);color:#fff;border:0;border-radius:6px;padding:10px 14px;margin:4px 4px 4px 0;font:600 15px system-ui;text-decoration:none;cursor:pointer}
table{width:100%;border-collapse:collapse}td,th{border:1px solid var(--line);padding:6px;text-align:left}
.links a{display:block;padding:4px 0}.mute{color:var(--mute);font-size:.9rem}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;gap:8px;padding:8px;background:var(--card);border-top:1px solid var(--line)}.bar a{flex:1;text-align:center}
dialog{background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:10px;width:min(94vw,520px)}
@media print{header,footer,.bar,.noprint{display:none!important}body{background:#fff;color:#000}}
"""

JS = r"""
(function(){
var d=document,b=d.body,$=function(i){return d.getElementById(i)},C=window.SITE_CONFIG||{};
var admin=/[?&]admin=1/.test(location.search);
if(admin){try{C=Object.assign({},C,JSON.parse(localStorage.getItem('ownerDraft')||'{}'))}catch(e){}}
var now=new Date(),today=now.toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'});
d.querySelectorAll('.today-date').forEach(function(e){e.textContent=today});
function theme(t){d.documentElement.dataset.theme=t}
try{var t=localStorage.getItem('theme');if(t)theme(t)}catch(e){}
$('theme').onclick=function(){var c=d.documentElement.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');var n=c==='dark'?'light':'dark';theme(n);try{localStorage.setItem('theme',n)}catch(e){}};
var val=function(i){var e=$(i);return e?Math.max(0,parseFloat(e.value)||0):0};
var inr=function(n){return '₹'+Math.round(n).toLocaleString('en-IN')};
var fx=function(n){return n.toLocaleString('en-IN',{maximumFractionDigits:2})};
window.EMPIRE_COUPON=window.EMPIRE_COUPON||'';
function message(){
 var s=b.dataset,m='🔥 NEW PROPERTY & CONSTRUCTION ENQUIRY — '+(s.service||'Land & construction')+' in '+(s.locality||'my area')+', '+(s.city||'')+' (PIN '+(s.pincode||'-')+')';
 if(window.EMPIRE_COUPON)m+=' — Coupon: '+window.EMPIRE_COUPON;
 if($('ptype'))m+='\nProject: '+$('ptype').value+'\nTimeline: '+$('when').value+($('loan').checked?'\nI want home-loan help':'');
 return m}
window.updateLead=function(){
 var s=b.dataset,o={},X=window.EMPIRE_OVERRIDES||{};
 [C,X].forEach(function(src){[['byService',s.service],['byLocality',s.locality],['bySlug',s.slug]].forEach(function(k){if(src[k[0]]&&src[k[0]][k[1]])Object.assign(o,src[k[0]][k[1]])})});
 var wa=String(o.wa||X.wa||C.wa||s.defaultWa).replace(/\D/g,''),ph=o.phone||X.phone||C.phone||s.phone||('+'+wa);
 window.EMPIRE_ACTIVE_WA=wa;window.EMPIRE_ACTIVE_PHONE=ph;
 d.querySelectorAll('.wa').forEach(function(a){a.href='https://wa.me/'+wa+'?text='+encodeURIComponent(message())});
 d.querySelectorAll('.call').forEach(function(a){a.href='tel:'+String(ph).replace(/[^\d+]/g,'')});
 var sp=o.sponsorHtml||X.sponsorHtml||C.sponsorHtml;if(sp&&$('empire-sponsor-slot'))$('empire-sponsor-slot').innerHTML=sp;
 var loan=o.loanUrl||C.loanUrl;if(loan&&/^https?:\/\//.test(loan)&&$('loanlink')){$('loanlink').href=loan;$('loanlink').hidden=false}
};
var last='';
function calc(){
 if(!$('plot'))return;
 var sq=val('plot')*val('unit');
 $('o1').textContent=fx(sq)+' sq ft\n'+fx(sq/9)+' sq yards\n'+fx(sq*0.09290304)+' sq m\n'+fx(sq/43560)+' acres';
 var p=val('price'),m=p*val('male')/100,f=p*val('female')/100,r=p*val('reg')/100;
 $('o2').textContent='Male buyer: duty '+inr(m)+' + registration '+inr(r)+' = '+inr(m+r)+'\nFemale buyer: duty '+inr(f)+' + registration '+inr(r)+' = '+inr(f+r);
 var a=val('area'),x=parseFloat($('tier').value),t=a*val('rate')*x;$('areav').textContent=a;
 $('o3').textContent='Estimated total: '+inr(t)+'\nCivil (about 60%): '+inr(t*0.6)+'\nFinishing (about 40%): '+inr(t*0.4)+'\nCement: about '+fx(Math.round(a*0.4))+' bags\nSteel: about '+fx(a*4)+' kg';
 last=(b.dataset.locality||'')+': '+a+' sq ft, '+$('tier').selectedOptions[0].text+'\n'+$('o3').textContent;
}
d.addEventListener('input',function(){calc();window.updateLead()});
if($('copy'))$('copy').onclick=function(){var el=this;navigator.clipboard.writeText(last).then(function(){el.textContent='Copied'},function(){prompt('Copy the estimate:',last)})};
if($('print'))$('print').onclick=function(){window.print()};
if($('quote'))$('quote').onclick=function(){window.open('https://wa.me/'+window.EMPIRE_ACTIVE_WA+'?text='+encodeURIComponent(message()+'\n\n'+last),'_blank')};
if($('share'))$('share').onclick=function(){
 window.open('https://wa.me/?text='+encodeURIComponent('Land aur construction cost calculator: '+location.origin+location.pathname),'_blank');
 setTimeout(function(){window.EMPIRE_COUPON=C.coupon||b.dataset.coupon;$('code').textContent='आपका कूपन: '+window.EMPIRE_COUPON;window.updateLead()},2500)};
calc();window.updateLead();
function slot(){if(!C.adHtml||!$('adslot'))return;$('adslot').innerHTML=C.adHtml;$('adslot').querySelectorAll('script').forEach(function(o){var n=d.createElement('script');[].forEach.call(o.attributes,function(a){n.setAttribute(a.name,a.value)});n.text=o.text;o.replaceWith(n)})}
slot();
if(admin){
 var g=d.createElement('dialog'),keys=['wa','phone','coupon','sponsorHtml','adHtml','loanUrl'];
 g.innerHTML='<h2>⚙ Owner Studio</h2>'+keys.map(function(k){return '<label>'+k+'<input id="os_'+k+'"></label>'}).join('')+'<button id="os_save">Preview on this device</button><button id="os_dl">Download Ready config.js</button><button id="os_x">Close</button>';
 b.appendChild(g);keys.forEach(function(k){$('os_'+k).value=C[k]||''});
 var read=function(){var o=Object.assign({},C);keys.forEach(function(k){o[k]=$('os_'+k).value.trim()});return o};
 $('os_save').onclick=function(){try{localStorage.setItem('ownerDraft',JSON.stringify(read()))}catch(e){}location.reload()};
 $('os_dl').onclick=function(){var a=d.createElement('a');a.href=URL.createObjectURL(new Blob(['window.SITE_CONFIG='+JSON.stringify(read(),null,2)+';'],{type:'text/javascript'}));a.download='config.js';a.click()};
 $('os_x').onclick=function(){g.close()};g.showModal();
}
})();
"""

def page(path, title, desc, body, crumbs, data=None, extra=None):
    canon = url(path)
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": url(p)} for i, (n, p) in enumerate(crumbs, 1)]},
        {"@type": "WebPage", "@id": canon, "name": title, "dateModified": UPDATED}] + (extra or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    attrs = dict(data or {})
    attrs.setdefault("default-wa", WA)
    attrs["coupon"] = COUPON
    at = "".join(' data-%s="%s"' % (k, E(v)) for k, v in attrs.items())
    write(path + "index.html", f"""<!doctype html><html lang="en"><head><meta name="google-site-verification" content="bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4" /><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title>
<meta name="description" content="{E(desc)}"><meta name="robots" content="index,follow">
<link rel="canonical" href="{E(canon)}"><meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{E(canon)}">
<link rel="alternate" type="application/rss+xml" title="Live Land &amp; Construction Rates RSS" href="{SITE}/feed.xml">
<link rel="stylesheet" href="/assets/app.css"><script type="application/ld+json">{ld}</script>
<script type="speculationrules">{{"prerender":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script></head>
<body{at}><header>{link("", "Land & Construction Hub")} | {link("all-guides/", "All guides")} <button id="theme">Dark / light</button>
<div class="mute">Today: <span class="today-date">{TODAY.day} {TODAY.strftime("%B %Y")}</span>. Rate data last updated: <span class="live-date">{NICE}</span></div></header>
<main>{body}<div id="adslot" class="noprint"></div></main>
<footer class="mute"><p>Estimates only. Confirm land units, stamp duty, registration fees and rates with the Sub-Registrar office or a qualified professional.</p>
<p>Our other portals: {" | ".join('<a href="https://%s.onrender.com">%s</a>' % (s, s.replace("-", " ")) for s in SISTERS)}</p></footer>
<nav class="bar"><a class="btn call" href="tel:+{WA}">📞 Call Now</a><a class="btn wa" href="https://wa.me/{WA}">💬 WhatsApp</a></nav>
<script src="/config.js"></script><script src="/assets/app.js"></script></body></html>""")

def landing(r, mesh):
    svc, loc, city, st = r["service"], r["locality"], r["district_city"], r["state_country"]
    pin, unit = r["pincode"], r["local_land_unit"] or "Sq Ft"
    u, duty, rate = num(r["unit_to_sqft"], 1), num(r["stamp_duty_pct"]), num(r["construction_sqft_inr"])
    title = f"{svc} in {loc}, {city} – PIN {pin} ({MONTH})"
    answer = (f"In {loc}, {city} (PIN {pin}), 1 {unit} = {u:g} sq ft, listed stamp duty is {duty:g}% and "
              f"construction is about {inr(rate)} per sq ft. Landmark: {r['landmark'] or 'not listed'}. "
              f"Typical turnaround: {r['turnaround'] or 'on request'}.")
    units = [(unit, u)] + [x for x in (("Decimal", 435.6), ("Guntha", 1089), ("Cent", 435.6), ("Sq Ft", 1), ("Acre", 43560))
                           if x[0].lower() != unit.lower()]
    opts = "".join('<option value="%g">%s</option>' % (v, E(n)) for n, v in units)
    price, area = 2000000, 1200
    d, reg, total = price * duty / 100, price * 0.01, area * rate
    faq = f'<h2>{E(r["faq_q"])}</h2><p>{E(r["faq_a"])}</p>' if r["faq_q"] and r["faq_a"] else ""
    body = f"""<h1>{E(svc)} in {E(loc)}, {E(city)}</h1><p class="card answer">{E(answer)}</p>
<div id="empire-sponsor-slot" class="card noprint"><b>Local builder or property dealer in {E(city)}?</b><br>क्या आप {E(city)} में बिल्डर या प्रॉपर्टी डीलर हैं? इस पेज पर विज्ञापन के लिए संपर्क करें।<br>
<a class="btn" href="https://wa.me/{WA}?text={E("Partner%20enquiry")}">Ask about sponsoring this page</a></div>
<section class="card"><h2>Land area converter</h2><label>Plot size<input id="plot" type="number" min="0" value="1"></label><label>Unit<select id="unit">{opts}</select></label>
<output id="o1">{u:,.2f} sq ft
{u/9:,.2f} sq yards
{u*0.09290304:,.2f} sq m
{u/43560:,.4f} acres</output></section>
<section class="card"><h2>Stamp duty and registry fee</h2><label>Property value (₹)<input id="price" type="number" min="0" value="{price}"></label>
<label>Stamp duty, male buyer (%)<input id="male" type="number" step="0.1" value="{duty:g}"></label>
<label>Stamp duty, female buyer (%) – change if your state gives a concession<input id="female" type="number" step="0.1" value="{duty:g}"></label>
<label>Registration fee (%) – assumed 1, please verify<input id="reg" type="number" step="0.1" value="1"></label>
<output id="o2">Duty {inr(d)} + registration {inr(reg)} = {inr(d+reg)}</output></section>
<section class="card"><h2>House construction cost</h2><label>Built-up area: <b id="areav">{area}</b> sq ft<input id="area" type="range" min="500" max="5000" step="50" value="{area}"></label>
<label>Base rate (₹ per sq ft)<input id="rate" type="number" min="0" value="{rate:g}"></label>
<label>Finish<select id="tier"><option value="1">Standard</option><option value="1.25">Premium</option><option value="1.6">Luxury</option></select></label>
<output id="o3">Estimated total: {inr(total)}
Civil (about 60%): {inr(total*0.6)}
Finishing (about 40%): {inr(total*0.4)}
Cement: about {area*0.4:g} bags
Steel: about {area*4} kg</output>
<p class="noprint"><button id="copy">Copy summary</button><button id="print">Print / PDF estimate</button><button id="quote">Share quote on WhatsApp</button></p></section>
<section class="card noprint"><h2>Get a quote and home-loan help</h2><label>Step 1: project<select id="ptype"><option>Plot Registry</option><option>New House Build</option><option>Duplex Turnkey</option></select></label>
<label>Step 2: timeline<select id="when"><option>Immediate</option><option>This Month</option><option>3 Months</option></select></label>
<label><input id="loan" type="checkbox"> I want home-loan help</label><br><a class="btn wa" href="https://wa.me/{WA}">Send my enquiry</a> <a id="loanlink" hidden rel="sponsored noopener" href="#">Home-loan partner (sponsored)</a></section>
<section class="card noprint"><h2>🎁 VIP कूपन</h2><p>इस कैलकुलेटर को WhatsApp ग्रुप में शेयर करें और पाएँ: Free 2D Floor Plan + ₹5,000 OFF Construction BOQ.</p>
<button id="share">Share on WhatsApp and unlock</button><output id="code"></output></section>
<section class="card"><h2>Before you hire a builder</h2><table><tr><th>Ask for</th><th>Warning sign</th></tr>
<tr><td>Written, itemised BOQ</td><td>Verbal lump-sum price</td></tr><tr><td>Named cement and steel brands</td><td>“Good quality” with no brand</td></tr>
<tr><td>Stage-wise payments</td><td>Large advance</td></tr><tr><td>Past sites you can visit</td><td>No references</td></tr></table></section>
{faq}<h2>Related guides</h2><div class="links">{"".join(mesh)}</div>"""
    extra = [{"@type": "HomeAndConstructionBusiness", "name": NAME, "url": SITE + "/", "telephone": "+" + WA,
              "areaServed": f"{loc}, {city}, {st} {pin}"}]
    if faq:
        extra.append({"@type": "FAQPage", "dateModified": UPDATED, "mainEntity": [{"@type": "Question", "name": r["faq_q"],
                      "acceptedAnswer": {"@type": "Answer", "text": r["faq_a"]}}]})
    page(r["slug"] + "/", title, answer[:158], body,
         [("Home", ""), (city, f"city/{r['cs']}/"), (svc, r["slug"] + "/")],
         {"slug": r["slug"], "locality": loc, "service": svc, "pincode": pin, "landmark": r["landmark"],
          "city": city, "phone": r["phone"], "default-wa": WA}, extra)

def hub(base, heading, rows, size=500):
    """Paginated hub. Returns every URL path it wrote."""
    made, n = [], max(1, math.ceil(len(rows) / size))
    paths = [base if i == 0 else f"{base}{i+1}/" for i in range(n)]
    for i, p in enumerate(paths):
        items = "".join(link(r["slug"] + "/", f'{r["service"]} – {r["locality"]}') for r in rows[i*size:(i+1)*size])
        pager = " ".join(link(q, str(j+1)) for j, q in enumerate(paths)) if n > 1 else ""
        title = heading + (f" (page {i+1})" if i else "")
        page(p, title, title + ": converter, stamp duty and construction cost guides.",
             f'<h1>{E(title)}</h1><div class="links card">{items}</div><p>{pager}</p>', [("Home", ""), (heading, p)])
        made.append(p)
    return made

def pick(rng, pool, me, k, ok=lambda x: True):
    """Sample up to k rows without scanning a huge pool."""
    got = []
    for x in rng.sample(pool, min(len(pool), 60)):
        if x is not me and ok(x) and x not in got:
            got.append(x)
            if len(got) == k:
                break
    return got

def load():
    rows, seen = [], set()
    limit = int(os.environ.get("MAX_PAGES", "0"))
    with open("data.csv", encoding="utf-8-sig", newline="") as f:
        for raw in csv.DictReader(f):
            r = {k: (v or "").strip() for k, v in raw.items() if k}
            if not (r.get("slug") and r.get("service") and r.get("district_city")):
                continue
            s = base = slugify(r["slug"])
            i = 2
            while s in seen or s in RESERVED:
                s, i = f"{base}-{i}", i + 1
            seen.add(s)
            r["slug"], r["cs"], r["ps"] = s, slugify(r["district_city"]), slugify(r["pincode"] or "na")
            rows.append(r)
            if limit and len(rows) >= limit:
                break
    return rows

def main():
    rows = load()
    if not rows:
        raise SystemExit("No usable rows in data.csv")
    cities, pins, services, state_services, city_names = {}, {}, {}, {}, {}
    for r in rows:
        cities.setdefault(r["cs"], []).append(r)
        pins.setdefault(r["ps"], []).append(r)
        services.setdefault(r["service"], []).append(r)
        state_services.setdefault((r["service"], r["state_country"]), []).append(r)
        city_names.setdefault(r["cs"], r["district_city"])
    write("assets/app.css", CSS)
    write("assets/app.js", JS)
    write("config.js", "window.SITE_CONFIG=" + json.dumps({"wa": WA, "coupon": COUPON, "phone": "", "sponsorHtml": "",
          "adHtml": "", "loanUrl": "", "bySlug": {}, "byLocality": {}, "byService": {}}, indent=2) + ";\n")
    urls = [("", "1.0")]
    for n, r in enumerate(rows, 1):
        rng = random.Random(r["slug"])
        same = pick(rng, cities[r["cs"]], r, 3, lambda x: x["service"] != r["service"])
        other = lambda x: x["cs"] != r["cs"] and x not in same
        near = pick(rng, state_services[(r["service"], r["state_country"])], r, 3, other)
        near += pick(rng, services[r["service"]], r, 3 - len(near), lambda x: other(x) and x not in near)
        chosen = same + near
        chosen += pick(rng, rows, r, 6 - len(chosen), lambda x: x not in chosen)
        mesh = [link(x["slug"] + "/", f'{x["service"]} – {x["locality"]}, {x["district_city"]}') for x in chosen]
        mesh += [link(f'city/{r["cs"]}/', f'All guides in {r["district_city"]}'), link(f'pincode/{r["ps"]}/', f'PIN {r["pincode"]} hub')]
        landing(r, mesh)
        urls.append((r["slug"] + "/", "0.8"))
        if n % 5000 == 0:
            print(n, "pages", flush=True)
    for cs, rs in cities.items():
        urls += [(p, "0.9") for p in hub(f"city/{cs}/", f"Land and construction guides: {city_names[cs]}", rs)]
    for ps, rs in pins.items():
        urls += [(p, "0.9") for p in hub(f"pincode/{ps}/", f"PIN {rs[0]['pincode']} land guides", rs)]

    # Crawl directory
    size, total = 1000, math.ceil(len(rows) / 1000)
    for i in range(total):
        items = "".join(link(r["slug"] + "/", f'{r["service"]} – {r["locality"]}, {r["district_city"]}') for r in rows[i*size:(i+1)*size])
        p = f"all-guides/page-{i+1}.html"
        tmp = f"all-guides/_t{i}/"
        page(tmp, f"All guides, page {i+1}", f"Directory page {i+1} of land and construction guides.",
             f'<h1>All guides, page {i+1}</h1><div class="links">{items}</div>', [("Home", ""), ("All guides", "all-guides/")])
        with open(os.path.join(OUT, tmp, "index.html"), encoding="utf-8") as f:
            text = f.read().replace(url(tmp), url(p))
        write(p, text)
        os.remove(os.path.join(OUT, tmp, "index.html"))
        os.rmdir(os.path.join(OUT, tmp))
        urls.append((p, "0.9"))
    city_grid = "".join(link(f"city/{c}/", city_names[c]) for c in sorted(cities))
    pin_grid = "".join(link(f"pincode/{p}/", pins[p][0]["pincode"] or "No PIN") for p in sorted(pins))
    page("all-guides/", "All guides directory", "Every city, PIN code and guide page.",
         "<h1>All guides</h1><p>" + " ".join(link(f"all-guides/page-{i+1}.html", f"Page {i+1}") for i in range(total))
         + f'</p><h2>Cities and districts</h2><div class="links">{city_grid}</div><h2>PIN codes</h2><div class="links">{pin_grid}</div>',
         [("Home", ""), ("All guides", "all-guides/")])
    urls.append(("all-guides/", "0.9"))

    featured = [random.Random(c).choice(cities[c]) for c in random.Random(SITE).sample(sorted(cities), min(30, len(cities)))]
    page("", NAME, "Land unit converter, stamp duty calculator and house construction cost estimator.",
         f'<h1>{E(NAME)}</h1><p class="card answer">Pick your city or PIN code for land conversion, stamp duty and construction estimates. Rates data for {MONTH}.</p>'
         + '<h2>Featured guides</h2><div class="links">' + "".join(link(r["slug"] + "/", f'{r["service"]} – {r["locality"]}, {r["district_city"]}') for r in featured)
         + f'</div><h2>Cities</h2><p>{" · ".join(link(f"city/{c}/", city_names[c]) for c in sorted(cities))}</p>'
         + f'<h2>PIN codes</h2><p>{" · ".join(link(f"pincode/{p}/", pins[p][0]["pincode"] or "No PIN") for p in sorted(pins)[:200])} {link("all-guides/", "All PIN codes")}</p>',
         [("Home", "")])

    # Sitemaps, feed, crawler files
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    ns = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
    count = math.ceil(len(urls) / 10000)
    for i in range(count):
        write(f"sitemap-{i+1}.xml", head + f"<urlset {ns}>\n" + "".join(
            f"<url><loc>{E(url(p))}</loc><lastmod>{UPDATED}</lastmod><priority>{pr}</priority></url>\n"
            for p, pr in urls[i*10000:(i+1)*10000]) + "</urlset>\n")
    index = head + f"<sitemapindex {ns}>\n" + "".join(
        f"<sitemap><loc>{SITE}/sitemap-{i+1}.xml</loc><lastmod>{UPDATED}</lastmod></sitemap>\n" for i in range(count)) + "</sitemapindex>\n"
    write("sitemap-index.xml", index)
    write("sitemap.xml", index)
    days, months = "Mon Tue Wed Thu Fri Sat Sun".split(), "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    pub = f"{days[UPD.weekday()]}, {UPD.day:02d} {months[UPD.month-1]} {UPD.year} 00:00:00 +0530"
    items = "".join(
        f'<item><title>{E(r["service"] + " in " + r["locality"] + ", " + r["district_city"])}</title><link>{url(r["slug"]+"/")}</link>'
        f'<guid>{url(r["slug"]+"/")}</guid><pubDate>{pub}</pubDate><description>{E(r["faq_a"] or r["service"])}</description></item>\n'
        for r in rows[:300])
    write("feed.xml", head + f'<rss version="2.0"><channel><title>Live Land &amp; Construction Rates</title><link>{SITE}/</link>'
          f"<description>Land and construction guides</description><lastBuildDate>{pub}</lastBuildDate>\n{items}</channel></rss>\n")
    bots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ("Googlebot", "Bingbot", "OAI-SearchBot", "PerplexityBot", "GPTBot", "*"))
    write("robots.txt", bots + f"Sitemap: {SITE}/sitemap-index.xml\nSitemap: {SITE}/feed.xml\n")
    write("llms.txt", f"# {NAME}\n\n> Land unit conversion, stamp duty and construction cost estimates. Verify with official sources.\n\n"
          f"- [All guides]({SITE}/all-guides/)\n- [Sitemap]({SITE}/sitemap-index.xml)\n")
    write("_headers", "/*\n  X-Robots-Tag: index, follow\n  Cache-Control: public, max-age=3600\n")
    files = sum(len(f) for _, _, f in os.walk(OUT))
    print(f"Done: {len(rows)} guides, {len(urls)} URLs, {count} sitemaps, {files} files in {OUT}/")
    if files > 20000:
        print("WARNING: over 20,000 files. Cloudflare Pages Free will reject this; use MAX_PAGES or another plan/host.")

if __name__ == "__main__":
    main()
