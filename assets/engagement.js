(async () => {
  const el = document.getElementById('engagement-records');
  const featured = document.getElementById('engagement-featured');
  const q = document.getElementById('engagement-search');
  const k = document.getElementById('engagement-kind');
  const y = document.getElementById('engagement-year');
  const count = document.getElementById('engagement-count');
  const ja = document.documentElement.lang === 'ja';
  const labels = {'Media coverage':'メディア掲載','Interview':'インタビュー','Public scholarship':'一般向け記事・解説','Policy research':'政策関連の研究活用','Parliamentary evidence':'議会への証言・資料','Research discussion':'研究の紹介','International engagement':'国際交流'};
  const symbols = {'Media coverage':'news','Interview':'audio','Public scholarship':'writing','Policy research':'document','Parliamentary evidence':'document','Research discussion':'writing','International engagement':'globe'};
  const descriptions = {'Illustrative photograph':'イメージ写真','Article photograph':'記事の写真','Existing personal-site image':'個人サイト掲載画像','Illustrative BBC photograph':'BBCの参考写真','Illustrative NHS photograph':'NHSの参考写真','Illustrative policing photograph':'警察の参考写真','Related research photograph':'関連研究の写真','Illustrative Parliament photograph':'英国議会の参考写真','House of Lords research coverage':'英国貴族院の研究紹介','Parliamentary evidence session':'議会での証言','Illustrative Japanese election photograph':'日本の選挙の参考写真','Publisher report cover':'発行元の報告書表紙','Illustrative fish and chips photograph':'フィッシュ・アンド・チップスの参考写真','Image used in the media archive':'メディア掲載画像','Graphic from the original 2019 research':'2019年の研究の図表','Illustrative photograph of a Cornish chip shop':'コーンウォールのフィッシュ・アンド・チップス店（参考写真）','Illustrative Thai meal':'タイ料理の参考写真','Video thumbnail':'動画のサムネイル'};
  const params=new URLSearchParams(location.search);
  const language=document.getElementById('evidence-language');
  const role=document.getElementById('evidence-role');
  const reset=document.getElementById('evidence-reset');
  const translated={'Simplified Chinese':'中国語（簡体字）','Russian':'ロシア語','Indirect citation':'報道を通じた引用','Co-author citation':'共著者による引用','Software reuse':'ソフトウェアの利用','Teaching material':'授業資料','Translated abstract':'翻訳要旨','Press release':'プレスリリース','English':'英語','Spanish':'スペイン語','Portuguese':'ポルトガル語','French':'フランス語','Traditional Chinese':'中国語（繁体字）','Danish':'デンマーク語','German':'ドイツ語','Greek':'ギリシャ語','Japanese':'日本語','Submission':'議会への意見提出','Citation':'引用','Figure reuse':'図の転載','Professional report':'専門機関の報告書','Interview':'インタビュー','Authored':'寄稿','Translated article':'翻訳記事','Opinion column':'論説','Editorial coverage':'報道記事','Media coverage':'メディア掲載','Research discussion':'研究に関する議論','International engagement':'国際交流','University release':'大学の発表'};
  const local=v=>ja?(translated[v]||v):v;
  function node(tag, txt='', cls='') {
    const n = document.createElement(tag);
    n.textContent = txt;
    if (cls) n.className = cls;
    return n;
  }
  function urlOK(s) { return typeof s==='string' && (/^https:\/\//.test(s)|| /^\/(?!\/)/.test(s)); }
  function label(s) {return ja?(labels[s]||s):s;}
  function fallback(x) {
    const n = node('div','','engagement-fallback engagement-fallback--'+(symbols[x.category]||'document'));
    n.setAttribute('aria-hidden','true');
    n.append(node('span',label(x.category),'engagement-fallback-type'),node('strong',x.org,'engagement-fallback-org'),node('span',x.date.slice(0,4),'engagement-fallback-year'));
    return n;
  }
  function card(x) {
    const a = node('article','','engagement-card');
    const visual = node('div','','engagement-visual');
    const cover = node('a','','engagement-cover');
    cover.href=x.url;
    cover.setAttribute('aria-label',x.title);
    const thumb=x.thumbnail;
    const noImage=fallback(x);
    if(thumb && urlOK(thumb.url)) {
      const img=node('img');
      img.alt='';
      img.loading='lazy';img.decoding='async';img.referrerPolicy='no-referrer';
      if(thumb.fit==='contain')visual.classList.add('engagement-visual--contain');
      img.addEventListener('error',()=>{if(!img.dataset.retried&&urlOK(thumb.original)&&img.src!==thumb.original){img.dataset.retried='1';img.src=thumb.original;return;}cover.replaceChildren(noImage);visual.classList.remove('engagement-visual--contain');const c=visual.querySelector('.engagement-credit');if(c)c.remove();});
      cover.append(img);
      img.src=thumb.url;
    } else cover.append(noImage);
    visual.append(cover);
    if(thumb&&urlOK(thumb.url)){
      const credit=node('div','','engagement-credit');
      const desc=ja?(descriptions[thumb.description]||thumb.description):thumb.description;
      if(desc)credit.append(document.createTextNode(desc+' · '));
      if(thumb.credit){
        const c=node(urlOK(thumb.source)?'a':'span',thumb.credit);
        if(urlOK(thumb.source))c.href=thumb.source;
        credit.append(c);
        if(thumb.license&&urlOK(thumb.license_url)){
          const license=node('a',thumb.license);license.href=thumb.license_url;
          credit.append(document.createTextNode(' · '),license);
        }
      }
      visual.append(credit);
    }
    const body=node('div','','engagement-card-body');
    body.append(node('div',local(x.relationship)||label(x.category),'eyebrow'),node('p',[x.org,x.date,local(x.language)].filter(Boolean).join(' · '),'engagement-meta'));
    const h=node('h3'), l=node('a',x.title);l.href=x.url;h.append(l);
    body.append(h,node('p',x.detail,'engagement-detail'));
    const links=node('div','','engagement-links');
    const read=node('a',ja?'原資料を読む →':'Read source →');read.href=x.url;links.append(read);
    const dois=x.related_dois?.length?x.related_dois:(x.doi?[x.doi]:[]);
    dois.forEach((doi,i)=>{const l=node('a',(ja?'関連論文':'Related research')+(dois.length>1?' '+(i+1):'')+' →');l.href='https://doi.org/'+doi;links.append(l);});
    body.append(links);
    if(x.editions?.length){
      const copies=node('div','','engagement-links');
      copies.append(node('span',ja?'転載先':'Republished by'));
      x.editions.forEach(c=>{
        if(!urlOK(c.url))return;
        const link=node('a',c.label);link.href=c.url;copies.append(link);
      });
      body.append(copies);
    }
    a.append(visual,body);return a;
  }
  try {
    const response=await fetch('/assets/engagement.json', {cache:'no-cache'});
    if(!response.ok)throw Error('load');
    const data=await response.json(),r=data.records.map(x=>ja ? {...x,title:x.title_ja||x.title,detail:x.detail_ja||x.detail,originalTitle:x.title} : x);
    for(const n of document.querySelectorAll('[data-engagement-metric]')) {
      const key=n.dataset.engagementMetric,v=data.metrics?.[key];
      if(Number.isFinite(v))n.textContent=(key.endsWith('_approx')?'~':'')+v.toLocaleString(ja?'ja-JP':'en-GB');
    }
    for(const n of document.querySelectorAll('[data-engagement-date]')) {
      if(/^\d{4}-\d{2}-\d{2}$/.test(data.as_of))n.textContent=new Date(data.as_of+'T00:00:00Z').toLocaleDateString(ja?'ja-JP':'en-GB',{year:'numeric',month:'long',day:'numeric',timeZone:'UTC'});
    }
    for(const [select,values] of [[k,[...new Set(r.map(x=>x.category))].sort()],[y,[...new Set(r.map(x=>x.date.slice(0,4)))].sort().reverse()]]) {
      for(const value of values){const o=node('option',label(value));o.value=value;select.append(o);}
    }
    if(featured) {
      const selection=(data.featured||[]).map(id=>r.find(x=>x.id===id)).filter(Boolean);
      featured.replaceChildren(...selection.map(card));
      if(!selection.length)featured.closest('section').hidden=true;
    }
    for(const [select,field] of [[language,'language'],[role,'relationship']]){
      if(!select)continue;
      for(const value of [...new Set(r.map(x=>x[field]).filter(Boolean))].sort()){
        const opt=node('option',local(value));opt.value=value;select.append(opt);
      }
    }
    const choices=[[k,'category'],[y,'year'],[language,'language'],[role,'role']].filter(([s])=>s);
    for(const [select,key] of choices)if([...select.options].some(o=>o.value===params.get(key)))select.value=params.get(key);
    q.value=params.get('q')||'';
    function render() {
      const query=q.value.trim().toLowerCase();
      const rows=r.filter(x=>(!language?.value||language.value===x.language)&&(!role?.value||role.value===x.relationship)&&(!k.value||x.category===k.value)&&(!y.value||x.date.startsWith(y.value))&&[x.title,x.originalTitle,x.org,x.category,label(x.category),x.detail,x.scope,x.date,x.doi,x.language,x.relationship,...(x.editions||[]).map(c=>c.label),...(x.related_dois||[])].join(' ').toLowerCase().includes(query));
      const url=new URL(location.href);
      for(const [control,key] of [[q,'q'],...choices]){
        if(control.value)url.searchParams.set(key,control.value);else url.searchParams.delete(key);
      }
      if(url.href!==location.href)history.replaceState(null,'',url);
      for(const link of document.querySelectorAll('header a[hreflang]')){
        const target=new URL(link.href);
        if(target.pathname.endsWith('/engagement/'))link.href=target.pathname+url.search+url.hash;
      }
      el.replaceChildren(...rows.map(card));
      count.textContent=rows.length+(ja?' 件':(rows.length===1?' record':' records'));
      if(!rows.length)el.append(node('p',ja?'該当する記録はありません。':'No matching records. Try another search or filter.','engagement-empty'));
    }
    reset?.addEventListener('click',()=>{q.value='';choices.forEach(([s])=>s.value='');render();q.focus();});
    [q,...choices.map(([s])=>s)].forEach(x=>x.addEventListener(x===q?'input':'change',render));
    render();
  } catch(e) {
    count.textContent=ja?'一覧を読み込めませんでした。下のデータリンクをご利用ください。':'Could not load the archive. Use the data link below.';
    if(featured)featured.closest('section').hidden=true;
  }
})();

