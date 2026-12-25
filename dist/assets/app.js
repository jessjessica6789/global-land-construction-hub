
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
