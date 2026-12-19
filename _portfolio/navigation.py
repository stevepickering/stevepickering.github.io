"""Generate direct links and an expanded site directory, including for the standalone essays."""
from pathlib import Path
from html import escape
import re
groups=[
 ('Research','研究',[
 ('research/','Research overview','研究概要'),('studies/','Study summaries','論文解説'),('publications/','Publications','研究業績'),('open-research/','Data and software','データ・ソフトウェア'),('research/funding/','Grants and collaborations','研究助成・共同研究'),('japan/','Japan','日本との共同研究'),('https://trusttracker.org/archive.php','TrustTracker archive ↗','調査アーカイブ ↗')]),
 ('Teaching','教育',[('education/','Education and teaching','教育活動'),('leadership/','Academic leadership','教育と運営'),('cases/koeltekaart/','Student project · Koeltekaart','学生プロジェクト')]),
 ('Writing & media','記事・メディア',[('writing/','Writing and media','記事・メディア一覧'),('writing/seriously-curious/','Seriously Curious','Seriously Curious'),('media/','Interviews and biographies','取材・略歴')]),
 ('Impact','社会的貢献',[('impact/','Policy and impact','政策・社会的貢献'),('cases/','Five case studies','事例紹介'),('engagement/','Engagement archive','社会活動の記録')]),
 ('About','プロフィール',[('about/','About Steve','プロフィール'),('cv/','Academic CV and PDFs','経歴書・PDF'),('cv/annual/','Annual record','年別の業績'),('mailto:s.d.pickering@uva.nl','Contact Steve','お問い合わせ')])]
def apply():
 pages={str(p).removesuffix('index.html'):p for p in Path('.').rglob('*.html') if not any(a.startswith(('.','_')) for a in p.parts)}
 for path,p in pages.items():
  s=p.read_text()
  if '<header>' not in s or 'class="brand"' not in s:continue
  ja=path.startswith('ja/')
  def label(en,jp):return escape(jp if ja else en)
  def url(u):
   if u.startswith('https:'):return u.replace('.org/','.org/ja/') if ja else u
   if u.startswith('mailto:'):return u
   assert u in pages,u
   return '/'+('ja/' if ja and 'ja/'+u in pages else '')+u
  def alink(u,en,jp):
   h=url(u)
   active=' aria-current="page"' if h=='/'+path else ''
   suffix=' (英語)' if ja and h.startswith('/') and not h.startswith('/ja/') else ''
   return f'<a href="{h}"{active}>{label(en,jp)}{suffix}</a>'
  brand='<a class="brand" href="'+url('')+'">Steve Pickering<b>.</b></a>'
  primary=[('research/','Research','研究'),('education/','Teaching','教育'),('impact/','Impact','社会的貢献'),('writing/','Writing','記事'),('publications/','Publications','研究業績'),('cv/','CV','経歴書'),('media/','Press','取材')]
  menu=''.join(alink(*item) for item in primary)
  directory='<nav class="sp-directory" aria-label="'+label('Site directory','サイトマップ')+'"><div class="wrap">'
  for en,jp,items in groups:
   directory+='<div><strong>'+label(en,jp)+'</strong>'+''.join(alink(*item) for item in items)+'</div>'
  directory+='</div></nav>'
  s=re.sub('<nav class="sp-directory".*?</nav>', '',s,flags=re.S)
  s=s.replace('<footer>',directory+'<footer>',1)
  plain=path.removeprefix('ja/')
  lang='<a class="sp-lang" lang="en" href="/'+plain+'">English</a>' if ja else '<a class="sp-lang" lang="ja" href="/ja/'+(plain if 'ja/'+plain in pages else '')+'">'+('日本語' if 'ja/'+plain in pages else '日本語トップ')+'</a>'
  nav='<nav aria-label="'+label('Main navigation','メインナビゲーション')+'">'+menu+'</nav>'
  new='<header><div class="wrap sp-nav">'+brand+nav+lang+'</div></header>'
  s=re.sub('<header>.*?</header>',lambda _:new,s,count=1,flags=re.S)
  s=s.replace('<script defer src="/assets/navigation.js"></script>','')
  if '/assets/navigation.css'  not in s:s=s.replace('</head>','<link rel="stylesheet" href="/assets/navigation.css"></head>',1)
  s=s.replace('/assets/navigation.css"', '/assets/navigation.css?v=2"')
  if 'href="/favicon.ico"' not in s:
   icons='<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48 64x64"><link rel="icon" type="image/png" sizes="96x96" href="/favicon.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">'
   s=s.replace('</head>',icons+'</head>',1)
  p.write_text(s)
if __name__=='__main__':apply()
