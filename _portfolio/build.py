"""Run from the personal site root. Supply TrustTracker checkout as argv[1] to refresh shared records."""
from pathlib import Path
from html import escape as e
from lxml import html
import json,re,sys
from urllib.parse import urljoin
from datetime import date
base='https://stevepickering.net'
tt='https://trusttracker.org/'
here=Path('_portfolio')
def write(path,s):
 p=Path(path);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def load(p): return json.loads(Path(p).read_text())
if len(sys.argv)>1:
 src=Path(sys.argv[1])
 records={p['doi'].lower():{k:p.get(k) for k in ('id','blurb','citation','data_url')} for p in load(src/'publications_catalogue.json') if p.get('doi')}
 write(here/'project.json',json.dumps({'studies':records,'cases':load(src/'impact_catalogue.json')},ensure_ascii=False,indent=2))
project=load(here/'project.json')
eng=load('assets/engagement.json')['records']
pubfile=Path('publications/index.html')
raw=re.sub(r'<span data-study>.*?</span>','',pubfile.read_text())
pubs=[]
for x in html.fromstring(raw).xpath('//article[@data-kind]'):
 a=x.xpath('./a')[0]
 pubs.append(dict(title=a.text_content(),url=a.get('href'),year=x.get('data-year'),kind=x.get('data-kind'),outlet=x.xpath('./span')[0].text_content().split(' · ')[1],by=(x.xpath('./span')[1].text_content() if len(x.xpath('./span'))>1 else '').split(' · ')[0]))
def source(key):
 return next(x['url'] for x in pubs if key in x['url'])
def link(url,label):return f'<a href="{e(url)}">{e(label)}</a>'
def links(items):return '<div class="routes">'+' '.join(link(u,t) for t,u in items)+'</div>'
def tiles(items):return '<div class="columns">'+''.join(f'<article class="tile"><div class="eyebrow">{e(k)}</div><h3>{link(u,t)} →</h3><p>{e(b)}</p></article>' for k,t,b,u in items)+'</div>'
def section(t,body):return '<section><h2>'+e(t)+'</h2>'+body+'</section>'
def para(s):return '<p>'+e(s)+'</p>'
def mark(s):return '<div class="eyebrow">'+e(s)+'</div>'
home=Path('index.html').read_text()
header=home[home.index('<body>'):home.index('<main')]
header=re.sub('<div class="language-switch".*?</div>','',header)
footer=home[home.index('<footer>'):]
urls=[]
def page(path,k,title,lead,body,meta=''):
 url=base+'/'+path+'/'
 urls.append(url)
 thumb='https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e6/Amsterdam-UvA_Roeterseiland.jpg/960px-Amsterdam-UvA_Roeterseiland.jpg'
 desc=e(lead)
 write(path+'/index.html',f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Steve Pickering</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{thumb}"><meta property="og:image:alt" content="University of Amsterdam campus"><meta property="og:type" content="article"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/site.css?v=20261206-3"><link rel="stylesheet" href="/assets/portfolio.css">{meta}
<script data-goatcounter="https://stevepickering.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script></head>{header}
<main id="main" class="wrap portfolio"><div class="pagehead">{mark(k)}<h1>{e(title)}</h1><p class="lead">{desc}</p></div>
{body}
<aside>{links([('Interview enquiries','/media/'),('Academic profile & CV','/cv/'),('Data and software','/open-research/'),('Case studies','/cases/')])}</aside></main>{footer}''')
def insert(path,body,token='</div><section',before=False):
 p=Path(path+'index.html')
 s=re.sub('<!--portfolio-->.*?<!--/portfolio-->','',p.read_text(),flags=re.S)
 i=s.index(token,s.index('<main'))+(0 if before else 6)
 p.write_text(s[:i]+'<!--portfolio-->'+body+'<!--/portfolio-->'+s[i:])
def promo(k,t,b,items):
 return f'<section class="tile">{mark(k)}<h2>{e(t)}</h2>{para(b)}<div class="actions">'+''.join(f'<a class="button alt" href="{e(u)}">{e(l)}</a>' for l,u in items)+'</div></section>'
mail='mailto:s.d.pickering@uva.nl'
video='https://parliamentlive.tv/Event/Index/156a0122-6fe8-4df4-8984-f50b6a069259'
transcript='https://committees.parliament.uk/oralevidence/15976/html/'
mapurl='https://www.koeltekaartamsterdam.nl/'
uva='https://www.uva.nl/en/news/2026/dutch-word-of-the-year-2026-koeltekaart'
programme='https://www.uva.nl/en/programmes/bachelors/computational-social-science/study-programme/lecturer-steve-pickering.html'
brief='https://trusttracker.org/bbc-funding-briefing.php'
identity='Steve Pickering is a political scientist at the University of Amsterdam and directs its BSc in Computational Social Science. His research compares public trust in Britain and Japan, from attitudes towards the BBC and NHK to confidence in health services, police and government.'
leadership='I helped design the University of Amsterdam’s BSc in Computational Social Science and became programme director in July 2026. Students combine programming and social research to investigate questions put to them by organisations outside the university.'
pedagogy='A working map tells us little about how students decided what belongs on it. Students need to explain who will use their work, whose experiences the data leave out and how they would test their assumptions. Descriptive feedback gives them specific decisions to revisit in the next version.'
grant='Yosuke Sunahara and I jointly led TrustTracker, a collaboration funded from 2022 to 2025 by the UK Economic and Social Research Council (ES/W011913/1) and the Japan Society for the Promotion of Science (JPJSJRP 20211704). Our teams used repeated surveys and experiments to compare public trust in Britain and Japan.'
qual='PhD in International Relations (2010), master’s degree in Peace Studies (1998) and BA (Hons) in Politics with Philosophy (1996), Lancaster University.'
caseinfo=[
('home-working','House of Lords','Who could work from home?', 'The House of Lords asked what the shift to home working meant for workers. Comparing England and Japan showed how much the answer depended on where people worked.', 'Martin Hansen, Yosuke Sunahara and I submitted written evidence. On 19 May 2025 I gave oral evidence to the Home-based Working Committee. We compared access to remote work and the reasons people gave for working at home.', 'In pooled surveys from September 2022 to December 2023, 41% in England and 21% in Japan reported more home working than before COVID-19. Someone who already worked at home every day could count as unchanged. That distinction matters when interpreting the gap.',0,'The committee drew on many witnesses. Its citation documents where our evidence entered the inquiry. It cannot establish how much weight the committee gave it.', [('Oral evidence · Q138–148',transcript),('Watch the hearing',video)]),
('bbc','House of Commons','What should the BBC provide?', 'Two people can agree that a broadcaster should deliver impartial news and disagree about whether they trust it or how to pay for it.', 'I compared trust in the BBC and NHK with Yosuke Sunahara and Martin Hansen. Martin and I then submitted evidence to the House of Commons BBC Royal Charter Review inquiry. I also wrote about the proposed funding changes for The Conversation.', 'Across 19 monthly surveys, mean trust in BBC news in England was 3.55 on a seven-point scale, close to the 3.52 for traditional news. In Japan, NHK scored 3.11 against 3.79 for traditional news. Those averages conceal political differences within each country.', 'Parliament published our written evidence as BBC0010. The i Paper covered the funding debate and my article in The Conversation examined the implications of extending payment to all households.', 'The trust comparison is peer reviewed. The December funding briefing presents preliminary research. Publication of our submission establishes participation in the review. The evidence here does not establish that ministers adopted our proposals.', [('Parliament · BBC0010',source('164617')),('The i Paper · 7 December',source('inews.co.uk/news/media/bbc')),('The Conversation · 16 December',source('everyone-will-have')),('Study in Communications',source('commun-2024'))]),
('vaccination','UK Health Security Agency','How does vaccination vary by religious affiliation?', 'A national public health review drew on our study of COVID-19 vaccination in England when examining inequalities by religion or belief.', 'Martin Hansen and I analysed survey responses from more than 12,000 people in England. We examined vaccination alongside religious identification, age, education and measures of trust.', 'Religious affiliation was associated with differences in vaccine uptake. The practical question for public health teams is what else differs between communities, including experiences of institutions. The survey alone cannot identify the mechanism.',1,'The audit provides evidence of use in a national review. It cannot tell us whether the research changed any particular vaccination programme or increased uptake.',[]),
('police','Onward','Whose confidence in the police?', 'An average for England can hide differences between women and men that vary with where people live. A policy report reproduced our estimates to illustrate that point.', 'I co-authored the study with Han Dorussen, Martin Hansen, Jason Reifler, Thomas Scotto, Yosuke Sunahara and Dorothy Yen. We estimated how trust in the police varied with gender and residence in London.', 'Women in London reported lower trust in the police than men in London. Comparing the predicted values for women and men inside and outside the capital makes the interaction visible. A single national comparison would miss that geographic detail.',2,'The estimates describe an association. They cannot establish why respondents differed. Reproduction of the figure documents independent use of the research and implies no endorsement of the report’s recommendations.',[]),
('koeltekaart','University of Amsterdam','Where can Amsterdam residents cool down?', 'Six Computational Social Science students worked with GGD Amsterdam and the City of Amsterdam to build a map that residents can use during hot weather.', 'Rens Wilderom supervised the students’ final-year Capstone. I helped design the degree programme and, as programme director, explained the significance of the project to UvA News. The students built the map.', 'Turning a public health question into a map requires choices about what qualifies as a cool place and how someone will find it. The project gives students an audience beyond their assessors. Residents can inspect and use the result themselves.', 'The map is publicly available. When Van Dale chose koeltekaart as its 2026 Word of the Year in the Netherlands and Belgium, UvA News told the story of the Amsterdam project.', 'Van Dale recognised the word. The students’ achievement was delivering a working public resource. Measuring its effect on heat exposure would require a separate evaluation.', [('Explore Koeltekaart Amsterdam',mapurl),('UvA News · English',uva),('UvA Nieuws · Nederlands','https://www.uva.nl/nieuws/2026/woord-van-het-jaar-2026-koeltekaart')])]
cases={}
for slug,org,title,intro,role,finding,use,limit,refs in caseinfo:
 if isinstance(use,int):
  row=project['cases'][use]
  use=row['use']
  refs=row['sources']+refs
 url='/cases/'+slug+'/'
 cases[slug]=(org,title,intro,role,finding,use,limit,refs)
 page('cases/'+slug,'Case study  /  '+org,title,intro,links([('Two-page case study · PDF',url+'case-study.pdf'),('All five cases','/cases/')])+section('My role',para(role))+section('What the work shows',para(finding))+section('Where it was used',para(use)+para(limit))+section('Check the evidence',links(refs)))
casegrid=tiles([(v[0],v[1],v[2],'/cases/'+k+'/') for k,v in cases.items()])
page('cases','Policy · Media · Education','Research and teaching in use','Follow the evidence from a survey question to a parliamentary report, or from a student project to a map that residents can use.',casegrid+links([('Search the full engagement record','/engagement/')]))
# Interpretation is keyed by stable project identifiers. Bibliography and data links come from the catalogues.
notes={
'brexit_closure':('brexit-finality','We asked 4,389 respondents across 13 monthly surveys in England how far Brexit had progressed. The distinction between formal withdrawal and a sense of political closure helps explain why the same legal milestone meant different things to different voters.'),
'wfh_distress_japan':('home-working-mental-health','We compared health and welfare workers with people employed elsewhere in Japan. The adjusted odds ratio for severe distress associated with increased home working was 2.25 in health and welfare services (95% CI 1.49–3.41). The estimate for other sectors was 1.05 (0.91–1.20). These observational data cannot establish causation.'),
'bbc_nhk':('bbc-trust','Across 19 monthly waves from December 2022 to June 2024, the BBC scored close to traditional news in England. In Japan, NHK scored below both traditional news and news on social media. The comparison puts each broadcaster in the context of its own media environment.'),
'ai_trust':('trust-in-ai','Two people might feel equally confident operating an AI tool yet differ in how much they trust the organisations deploying it. The study considers those institutional judgements alongside fear and optimism about the technology.'),
'elections_trust_japan':('elections-japan','An election gives us two questions to separate. Does trust change around the vote itself? And do supporters of winning parties respond differently from those whose parties lose? The Japanese surveys allow us to examine both.'),
'ai_public_admin':('ai-public-administration','Public administration covers many decisions that affect individuals directly. Comparing responses across two countries lets us examine whether support for a new tool depends on confidence in the people and institutions responsible for it.'),
'doctors_scientists':('scientists-doctors','People encounter a doctor in a consultation and a scientist in quite different circumstances. Measuring trust in the two professions separately lets us ask which social and political differences carry across both settings.'),
'organic_food':('organic-food','We asked how much extra people would pay for individual products. Comparing eggs, dairy and meat separately keeps the decision tied to the food someone actually buys. A stated premium remains a survey response, distinct from a purchase.'),
'academic_freedom':('academic-freedom','What does support for academic freedom look like outside universities? The study takes that question to the wider public and compares how attitudes differ with political outlook and institutional trust.'),
'ai_parliament':('ai-parliament','A system can help an elected representative analyse information or make the decision on that representative’s behalf. Respondents in the UK and Japan gave higher average support to assistance than to delegation.'),
'education_strikes':('education-strikes','We asked respondents in England about two groups of educators. Comparing teachers and university lecturers allows us to examine whether political divisions in attitudes to industrial action persist across educational settings.'),
'nhs_ethnicity':('healthcare-trust','Confidence in a health service and satisfaction with care answer different questions. Analysing them separately helps identify where reported experiences and broader institutional attitudes diverge.'),
'immigration':('immigration-preferences','In a conjoint experiment, people evaluate profiles that vary on several characteristics at once. This allows us to investigate which attributes shape preferences while accounting for other information about each applicant.'),
'police_england':('police-inequalities','An average difference between two groups can hide substantial variation within them. The study examines how social characteristics combine to shape reported confidence in policing across England.'),
'tracks_of_solidarity':('railway-strikes','We examine support for railway workers taking industrial action. The case makes it possible to ask how people weigh solidarity with workers alongside the disruption industrial action can cause.'),
'fish':('fish-chips-brexit','Places with more fish and chip shops tended to record stronger Leave support. Japanese restaurants and greater culinary diversity were associated with stronger Remain support. These are constituency patterns. They tell us little about how any individual customer voted.'),
'seaweed':('seaweed','The comparison asks what people see as attractive or off-putting about eating seaweed in two settings where familiarity with it differs. It connects a sustainability question to ordinary decisions about taste and meals.'),
'health_data':('health-records','A person may agree to share information with one organisation and decline to share the same record with another. The study examines how the recipient and the way the request is framed affect willingness to disclose.'),
'police_london':('police-trust','Comparing men and women across England as a whole can obscure a local difference. We examined the interaction between gender and London residence. Onward later reproduced the predicted values in its report on policing.'),
'religion_vaccine':('religion-vaccination','Over 12,000 survey responses from England allowed us to examine religious identification alongside age, education and trust. Differences between groups leave open several explanations, including differences in experience and access.'),
'hebf':('fertiliser','The source of a fertiliser is one consideration for consumers. Its proposed use is another. Comparing responses to different uses helps identify where the public might accept nutrients recovered from waste.'),
'doctors_nurses':('nhs-strikes','Asking about doctors and nurses separately lets us compare support for industrial action within one health service. The study connects attitudes towards the professions with wider views about politics and public institutions.'),
'waiting_times':('nhs-waiting-times','A long wait is a personal experience. Trust in the NHS concerns the service as a whole. We examine how the two are related while taking account of respondents’ social and political characteristics.')}
project['studies']['10.1016/j.geoforum.2025.104236']=dict(id='fish',data_url=source('2EFUTU'),citation='Pickering, S. & Tanaka, S. (2025)',blurb='What can the food on a British high street tell us about the politics of the constituency around it?')
def chart(title,rows,lo,hi):
 return '<figure class="figure"><figcaption>'+e(title)+'</figcaption>'+''.join(f'<div style="width:{100*(v-lo)/(hi-lo):.2f}%"><span>{e(label)}</span> <b>{v:.2f}</b></div>' for label,v in rows)+'</figure>'
charts={'bbc_nhk':chart('Mean trust in England · 1 to 7, starting at 1 · Table 1',[('BBC',3.55),('Traditional',3.52),('Social media',2.44)],1,7)+chart('Mean trust in Japan · same scale · Table 1',[('NHK',3.11),('Traditional',3.79),('Social media',3.40)],1,7),
'ai_parliament':chart('Support for AI assistance · 1 to 5, starting at 1',[('UK',2.12),('Japan',2.48)],1,5)+chart('Support for AI making decisions · same scale',[('UK',1.40),('Japan',2.21)],1,5)}
related={'bbc_nhk':'bbc','wfh_distress_japan':'home-working','religion_vaccine':'vaccination','police_london':'police'}
studies=[]
for p in pubs:
 doi=p['url'].removeprefix('https://doi.org/')
 q=project['studies'].get(doi.lower())
 if not q:continue
 id=q['id']
 if id not in notes:continue
 slug,note=notes[id]
 path='research/'+slug
 p['page']='/'+path+'/'
 p['data']=q['data_url']
 studies.append(p)
 title=p['title'];year=p['year'];journal=p['outlet'].split(' (')[0].split(', ')[0]
 authors=re.findall(r"([A-ZÖĞÇ][\w’'-]+, (?:[A-ZÖĞÇ]\. ?)+)",q['citation'].split('(')[0])
 authors=[a.strip() for a in authors]
 assert authors and any('Pickering' in a for a in authors),(id,authors)
 p['authors']=authors
 fields=[('citation_title',title),('citation_publication_date',year),('citation_journal_title',journal),('citation_doi',doi)]+[('citation_author',a) for a in authors]
 meta=''.join(f'<meta name="{k}" content="{e(v)}">' for k,v in fields)
 data={'@context':'https://schema.org','@type':'ScholarlyArticle','headline':title,'url':base+p['page'],'identifier':p['url'],'sameAs':p['url'],'datePublished':year,'author':[{'@type':'Person','name':a,**({'@id':base+'/#person'} if a.startswith('Pickering,') else {})} for a in authors],'isPartOf':{'@type':'Periodical','name':journal}}
 meta+='<script type="application/ld+json">'+json.dumps(data)+'</script>'
 bib='@article{'+authors[0].split(',')[0]+year+slug.replace('-','')+',\n'+',\n'.join('  '+k+' = {'+v.replace('&',r'\&')+'}' for k,v in [('title','{'+title+'}'),('author',' and '.join(authors)),('year',year),('journal',journal),('doi',doi),('url',p['url'])])+'\n}\n'
 ris='TY  - JOUR\n'+''.join('AU  - '+a+'\n' for a in authors)+f'TI  - {title}\nJO  - {journal}\nPY  - {year}\nDO  - {doi}\nUR  - '+p['url']+'\nER  - \n'
 for ext,val in [('ris',ris),('bib',bib)]:write(path+'/citation.'+ext,val)
 actions=[('Read the paper',p['url'])]
 if p['data']:actions.append(('Replication materials',p['data']))
 actions.append(('Full project summary',tt+'publications.php?publication='+id) if id!='fish' else ('Illustrated explainer','/writing/fish-and-chips-brexit.html'))
 body=links(actions)+section('Reading the evidence',para(note)+charts.get(id,''))
 if id in related:
  k=related[id];body+=section('Public engagement',links([(cases[k][1],'/cases/'+k+'/')]))
 coverage=[(r['org']+' · '+r['title'],r['url']) for r in eng if doi.lower() in [d.lower() for d in r.get('related_dois',[])]]
 if coverage:body+=section('Related coverage and public records',links(coverage[:5]))
 body+=section('Cite the paper',para(' · '.join(authors))+para(f'{title}. {journal} ({year}). ')+link(p['url'],doi)+'<p><a download href="citation.bib">Download BibTeX</a> · <a download href="citation.ris">Download RIS</a></p>')+links([('All publications','/publications/'),('More research summaries','/studies/')])
 page(path,journal+'  /  '+year,title,q['blurb'],body,meta)
assert len(studies)>=23
def addsummary(m):
 s=m.group()
 p=next((x for x in studies if 'href="'+x['url']+'"' in s),None)
 if p:s=s.replace('</article>','<span data-study>'+link(p['page'],'Research summary and citation files →')+'</span></article>')
 return s
pubfile.write_text(re.sub('<article [^>]*data-kind="article".*?</article>',addsummary,raw,flags=re.S))
def searchable(rows):
 return '''<label for="find">Filter by title, author, year or source</label><input id="find" type="search" placeholder="Try Japan, police or 2025"><p id="count" aria-live="polite"></p>'''+''.join('<article class="record">'+mark(k)+'<strong>'+link(u,t)+'</strong>'+b+'</article>' for k,t,b,u in rows)+'''<script>
const search=document.querySelector('#find'),rows=[...document.querySelectorAll('.record')];
function filterRows(){let n=0;for(const row of rows){row.hidden=!row.textContent.toLowerCase().includes(search.value.trim().toLowerCase());if(!row.hidden)n++}document.querySelector('#count').textContent=n+' of '+rows.length+' records'}
search.addEventListener('input',filterRows);filterRows()
</script>'''
page('studies','Research library','Inside the papers','Explore individual findings, the questions behind them and the data available for reuse. Each summary links to the original paper and downloadable citation files.',searchable([(p['outlet']+' · '+p['year'],p['title'],para(p['by']),p['page']) for p in studies]))
resources=[p for p in pubs if p['kind'] in ('data','software')]
def record(p):
 other=next((a for a in studies if (a['data'] or '').lower()==p['url'].lower()),None)
 return p['outlet']+' · '+p['year'],p['title'],para(p['by'])+(link(other['page'],'Read the associated study →') if other else ''),p['url']
page('open-research','Methods · Open science','Data and software','Find survey deposits, replication materials and tools for spatial analysis. Check the licence and access terms at each repository before reuse.',links([('Survey comparisons',tt+'archive.php'),('Harvard Dataverse','https://dataverse.harvard.edu/dataverse/trusttracker'),('Study summaries','/studies/')])+section('Spatial analysis',tiles([('Software',p['title'],'Build spatial grids for geographic research.' if 'Spatial' in p['title'] else 'Access infrastructure data in R.',p['url']) for p in resources if p['kind']=='software']))+section('Research deposits',searchable([record(p) for p in resources if p['kind']=='data'])))
topics=[
('Broadcasting','Who trusts the BBC and NHK?','How support for impartial news relates to trust in individual broadcasters and preferences over funding.','/cases/bbc/'),
('Political trust','Whose confidence do institutions lose?','How confidence in the police varies with gender and place, and what national averages miss.','/research/police-trust/'),
('British politics','When did Brexit feel finished?','Why a legal departure date and a sense of political closure can be years apart.','/research/brexit-finality/'),
('Japan','Do elections change political trust?','What Japanese election surveys reveal about winners, losers and the timing of a vote.','/research/elections-japan/'),
('AI and democracy','Who should make the decision?','How attitudes change when AI moves from assisting a politician to making a decision.','/research/ai-parliament/'),
('Home working','Who benefits from flexible work?','Evidence from England and Japan on access to remote work and differences between occupations.','/cases/home-working/')]
bio=identity+' He previously worked at Brunel University London, Kobe University, the University of Essex and Lancaster University. With Yosuke Sunahara, he jointly led TrustTracker, an international research collaboration supported by the ESRC and JSPS. He has given oral evidence to the House of Lords Home-based Working Committee and submitted written evidence with Martin Hansen on the BBC Royal Charter Review. His work also examines what happens when politicians use artificial intelligence, how people judge public services and what local food businesses reveal about voting patterns. In Amsterdam he helped design a degree in which students use data and programming to address questions from public and community organisations.'
page('media','For journalists and producers','Expert comment and interviews','For an interview or a check on a statistic, email me with your topic, outlet, deadline, time zone and preferred format. I’m based in Amsterdam.',f'<p><a class="button" href="{mail}?subject=Interview%20request">s.d.pickering@uva.nl</a></p>'+links([('Watch my House of Lords evidence',video),('Transcript · Q138–148',transcript),('Profile · PDF','/cv/profile.pdf')])+section('What I can discuss',tiles(topics))+section('Short biography',para(identity))+section('Longer biography',para(bio))+links([('Previous interviews and coverage','/engagement/'),('Request a press photograph',mail+'?subject=Press%20photograph')]))
career=load(here/'career.json')
def history(key):
 return ''.join('<article class="record">'+mark(row[0])+'<strong>'+e(row[1])+'</strong>'+(para(row[2]) if len(row)>2 else '')+'</article>' for row in career[key])
funding='Amounts refer to whole awards in the original currencies. They include collaborative projects for which I was a co-investigator.'
studentlinks=[('Fertiliser paper','/research/fertiliser/'),('Seaweed paper','/research/seaweed/')]
page('research/funding','Research leadership','Grants and collaborations',funding,history('grants')+section('UK and Japan',para(grant)+links([('TrustTracker methods and team',tt+'about.php'),('Historical survey archive',tt+'archive.php'),('Research in Japan','/japan/')])))
page('leadership','University of Amsterdam','Education and academic leadership',leadership,section('Building degree programmes',history('leadership'))+section('From coursework to publication',para(career['student'])+links(studentlinks)+para(career['supervision']))+section('From a partner’s question to a public resource',para(cases['koeltekaart'][3])+para(cases['koeltekaart'][4])+links([('Follow the project','/cases/koeltekaart/'),('Open the map',mapurl)]))+section('What should assessment capture?',para(pedagogy)+para('The external review panel’s final report of 21 May 2026 assessed the programme as meeting all four standards. That collective assessment preceded my appointment as director in July.'))+section('Teaching and partnerships',para('I completed the University Teaching Qualification (BKO) in 2024 and have held Fellowship of the Higher Education Academy since 2018. I welcome enquiries from organisations with a social question that students could investigate using data.')+links([('UvA lecturer profile',programme),('Open teaching videos','https://www.youtube.com/@StevePickering'),('Discuss a student project',mail+'?subject=Computational%20Social%20Science%20project')]))+section('International research leadership',para(grant)+links([('Project partners and methods',tt+'about.php'),('Grants and roles','/research/funding/'),('Research in Japan','/japan/'),('Survey archive',tt+'archive.php')])))
curious=[('Food and politics','What can a fish and chip shop tell us about Brexit?','Two kinds of restaurant, one referendum and the limits of what a map can tell us about voters.','/writing/fish-and-chips-brexit.html'),('Broadcasting','Who trusts public service broadcasters?','How the BBC and NHK compare with the other news people encounter.','/writing/bbc-nhk-trust.html'),('Democracy','Would you let AI vote for your MP?','Where people in Britain and Japan draw the line between advice and delegation.','/writing/seriously-curious/ai-vote/')]
page('writing/seriously-curious/ai-vote','Seriously Curious  /  Democracy','Would you let AI vote for your MP?','Imagine your MP is about to vote on a bill running to hundreds of pages. Would you mind if they used AI to help read it?',para('Now imagine the MP asks the same system to decide which way to vote. The bill is the same. So is the technology. What has changed is who exercises judgement.')+section('Two ways to use the same tool',para('In November 2024 we asked people in Britain and Japan about uses of AI in parliament. We measured support on a scale from one to five. In both countries, helping a parliamentarian attracted more support than taking a decision for them.')+charts['ai_parliament']+para('The gap between those two averages was 0.72 points in Britain and 0.27 in Japan. The Japanese average for assistance was still below the scale midpoint of three. Being more comfortable with one use than another is a long way from enthusiasm.'))+section('Who answers for the vote?',para('If your MP votes the wrong way, you can ask for an explanation. You can also vote for someone else. The next question I would ask is whether people feel they can still hold their representative to account when a machine has chosen the answer.')+para('The opening scenario illustrates the distinction. The study compared survey responses from 990 people in the UK and 2,117 in Japan. The chart shows sample averages and the differences above are descriptive.')+links([('Paper and data','/research/ai-parliament/'),('Chart source',tt+'research.php?theme=ai'),('More Seriously Curious','/writing/seriously-curious/') ])))
page('writing/seriously-curious','Essays · Steve Pickering','Seriously Curious','Short essays about what we can learn from the choices people make, from ordering a takeaway to delegating a vote.',tiles(curious))
titles=[('Professional profile · 2 pages','profile'),('Narrative CV · 5 pages','narrative'),('Academic CV and listed outputs','academic')]
page('cv','Steven David Pickering','Academic profile and CV',identity,links([(t+' · PDF','/cv/'+k+'.pdf') for t,k in titles]+[('Annual record','/cv/annual/')])+para('The extended CV includes the research outputs and public contributions listed on this site. It is a selected public record. The titles in the PDFs link to the original sources.')+section('Academic appointments',history('appointments')+para(qual))+section('Research leadership',para(grant)+links([('Grants and roles','/research/funding/'),('Explore the programme',tt+'about.php'),('Papers and replication materials','/studies/')]))+section('Education and service',para(leadership)+history('service')+section('Prizes and recognition',history('awards'))+para(career['digital'])+links([('Editorial team note',source('1478929919830835')),('Teaching and leadership','/leadership/'),('Public engagement','/engagement/')]))+section('Contact',link(mail,'s.d.pickering@uva.nl')))
# Keep the original bilingual navigation and insert self-contained entry points.
insert('education/',promo('Teaching practice','Designing a computational social science degree','How to assess the choices behind a student project, and what happens when a partner puts it to use.',[('Academic leadership','/leadership/'),('Koeltekaart case study','/cases/koeltekaart/')]))
insert('impact/',promo('Evidence in use','Five case studies','From testimony at Westminster to a map of Amsterdam. Each account links to the original evidence and explains my contribution.',[('Explore the cases','/cases/'),('Media enquiries','/media/')]))
insert('writing/',promo('Essays & interviews','Seriously Curious','What can a takeaway tell us about Brexit? Would you let AI vote for your MP?',[('Read the essays','/writing/seriously-curious/'),('For journalists','/media/')]))
insert('about/',promo('Academic profile','CV and biographies','Three versions of my CV, research and teaching partnerships, and biographies for event organisers.',[('Download a CV','/cv/'),('Biographies','/media/'),('Leadership','/leadership/')]))
insert('research/',promo('Research library','From a question to the data',grant,[('Study summaries','/studies/'),('Data and software','/open-research/'),('Grants and roles','/research/funding/'),('Historical comparisons',tt+'archive.php')]))
insert('publications/','<p>'+link('/studies/','Study summaries and citations')+' · '+link('/open-research/','Data and software')+' · '+link('/cv/','Academic CV')+'</p>','</div><p')
s=Path('index.html').read_text().replace('What do people believe, and why does it matter?','Who do we trust, and what happens when we don’t?').replace('<a class="button alt" href="/impact/">Policy and public engagement</a>','<a class="button alt" href="/media/">Interviews and speaking</a><a href="/cv/">CV and profile</a>')
s=s.replace('href="/publications/#brexit"','href="/research/brexit-finality/"')
write('index.html',s)
insert('', '<div class="actions" style="padding:0 0 2rem">'+ ' '.join(link(u,t) for t,u in [('Academic leadership','/leadership/'),('Case studies','/cases/'),('Data and software','/open-research/'),('Seriously Curious','/writing/seriously-curious/')])+'</div>','<section',True)
yr=max(p['year'] for p in pubs if p['kind']=='article')
yearly=[p for p in pubs if p['year']==yr]
yearbody=''
for title,kinds in [('Research publications',['article','chapter','book','review','editorial']),('Data and software',['software','data']),('Public writing and coverage',['media']),('Policy evidence',['impact'])]:
 group=[p for p in yearly if p['kind'] in kinds]
 if group:yearbody+=section(title+' ('+str(len(group))+')',''.join('<article class="record">'+mark(p['outlet'])+link(p.get('page',p['url']),p['title'])+'</article>' for p in group))
page('cv/annual','Annual record  /  '+yr,'Selected work in '+yr,'A year-by-year view of the latest publication year in my public catalogue. Counts refer to listed records, including independent coverage, and do not measure readership.',yearbody)
sitemap=Path('sitemap.xml').read_text()
sitemap=re.sub('<!--portfolio-->.*?<!--/portfolio-->','',sitemap,flags=re.S)
write('sitemap.xml',sitemap.replace('</urlset>','<!--portfolio-->\n'+''.join('  <url><loc>'+u+'</loc></url>\n' for u in urls)+'<!--/portfolio--></urlset>'))
# The PDFs use the same public data as the web pages. No private CV or register is an input.
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
for short,font in [('Serif','Serif'),('Sans','Sans'),('Bold','Sans-Bold')]:
 pdfmetrics.registerFont(TTFont(short,'/usr/share/fonts/truetype/dejavu/DejaVu'+font+'.ttf'))
W,H=A4
ink='#172d40';teal='#12636a';bronze='#815123'
stamp=date.today().strftime('%B %Y')
class Document:
 def __init__(self,path,title):
  self.c=Canvas(path,pagesize=A4,invariant=1)
  self.c.setTitle(title);self.c.setAuthor('Steve Pickering');self.n=0;self.case='cases/' in path
 def start(self,k,title):
  c=self.c
  if self.n:
   assert self.y>38,(self.n,self.y)
   c.showPage()
  self.n+=1
  c.setFillColor(ink);c.rect(0,H-9,W,9,fill=1,stroke=0)
  c.setFont('Bold',10);c.drawString(46,H-45,'STEVE PICKERING');c.setFont('Sans',9);c.drawRightString(W-46,H-45,'University of Amsterdam   /   '+stamp)
  c.setStrokeColor('#b2c3c6');c.line(46,57,W-46,57)
  c.setFillColor(teal);c.drawString(46,35,'stevepickering.net     /     s.d.pickering@uva.nl')
  c.linkURL(base+'/',(44,30,148,48));c.linkURL(mail,(151,30,285,48))
  c.drawRightString(W-46,35,str(self.n).zfill(2))
  self.y=H-98
  self.text(k.upper(),10,'Bold',bronze,after=19)
  self.text(title,26,'Serif',ink,after=15)
 def text(self,t,size=11,font='Sans',colour=ink,url=None,after=10):
  if self.case:
   if size in (12,14,15):size+=1
   after+=6
  elif self.n<=5:after+=3
  c=self.c;c.setFont(font,size);c.setFillColor(colour)
  for line in simpleSplit(t,font,size,W-92):
   c.drawString(46,self.y,line)
   if url:c.linkURL(urljoin(base,url),(46,self.y-3,46+pdfmetrics.stringWidth(line,font,size),self.y+size))
   self.y-=size*1.41
  self.y-=after
 def h(self,t):self.text(t,14,'Bold',teal,after=5)
 def href(self,t,url):self.text(t+'  →',10,'Bold',teal,url,after=7)
 def save(self):
  assert self.y>38,(self.n,self.y)
  self.c.save()
for slug,(org,title,intro,role,finding,use,limit,refs) in cases.items():
 d=Document('cases/'+slug+'/case-study.pdf',title)
 d.start('Case study   /   '+org,title)
 d.text(intro,15,'Serif',teal,after=20);d.h('My contribution');d.text(role,12,after=18)
 d.h('What the work shows');d.text(finding,12,after=16)
 d.href('View the case online','/cases/'+slug+'/')
 d.start(org+'   /   Evidence','Where the work was used')
 d.text(use,14,'Serif',teal,after=22);d.h('What can we conclude?');d.text(limit,12,after=20)
 d.h('Primary sources and further reading')
 for t,u in refs:d.href(t,u)
 d.href('Explore all five case studies','/cases/')
 d.save()
def cover(d):
 d.start('Political science   /   Computational social science','Steven David Pickering')
 d.text('Assistant Professor of Political Science  /  Programme Director, BSc Computational Social Science',15,'Serif',teal)
 d.text('I study how people judge public institutions, from national broadcasters to the police. I compare survey responses in Britain and Japan and bring the findings to policymakers and public audiences.',12);d.h('Academic appointments')
 d.text('University of Amsterdam since 2022. Previously Reader at Brunel University London and Assistant Professor at Kobe University, with earlier appointments at the universities of Essex and Lancaster.')
 d.h('International research');d.text(grant);d.href('Research grants and roles','/research/funding/')
 d.h('Education and qualifications');d.text(qual)
 d.text('Fellow of the Higher Education Academy since 2018. University Teaching Qualification (BKO), 2024.')
 d.href('Research, policy and media enquiries','/media/')
def second(d):
 d.start('Selected contributions','From research to public use')
 for k in ['home-working','bbc','vaccination','police','koeltekaart']:
  org,t,intro,role,finding,use,limit,refs=cases[k]
  d.h(org);d.text(use if k!='koeltekaart' else intro,10.5,after=4)
  d.href(t,'/cases/'+k+'/')
def narrative(d):
 cover(d);second(d)
 d.start('Research leadership','Comparing institutions')
 d.text('My early work examined how the way we measure distance and terrain shapes what we learn about conflict. The same concern with measurement runs through my research on trust. What exactly are people evaluating when they answer a survey question?',13,'Serif',teal)
 d.h('Geography and conflict');d.text('I developed tools for spatial analysis and examined the assumptions behind geographical measures in international relations.')
 d.href('Understanding Geography and War · Palgrave Macmillan',source('978-1-137-52217-7'))
 d.h('Comparing public service broadcasters');d.text(notes['bbc_nhk'][1]);d.href('BBC and NHK · Paper and replication material','/research/bbc-trust/')
 d.h('AI and democratic responsibility');d.text(notes['ai_parliament'][1]);d.href('Democracy by Algorithm?','/research/ai-parliament/')
 d.h('Open research');d.text('I publish data and replication materials alongside research and make the survey questions and methods accessible to other researchers.');d.href('Datasets and software','/open-research/')
 d.start('Teaching and leadership','Computational social science')
 d.text(leadership,14,'Serif',teal);d.h('From coursework to publication');d.text(career['student']);d.text(career['supervision'])
 d.h('A public health partnership');d.text(cases['koeltekaart'][3]);d.href('Koeltekaart Amsterdam',mapurl)
 d.h('Quality and educational practice');d.text(career['leadership'][0][1]);d.text(career['leadership'][1][1])
 d.href('Programme profile',programme);d.href('Teaching videos','https://www.youtube.com/@StevePickering')
 d.start('Academic and public service','Making research accessible')
 d.text('My public work includes explaining findings to journalists, giving evidence to parliamentary committees and publishing short essays about the social questions behind the data.',14,'Serif',teal)
 d.h('Parliamentary evidence');d.text(cases['home-working'][3]);d.href('House of Lords transcript',transcript)
 d.h('Public scholarship');d.text(cases['bbc'][3]);d.href('BBC Charter Review submission',source('164617'));d.href('The Conversation · BBC funding',source('everyone-will-have'))
 d.h('Editorial service');d.text('I edited Political Studies Review from 2018 to 2024 and joined the editorial board of Conflict Management and Peace Science in 2014. I also served as Chief External Examiner at Coventry University from 2017 to 2022.');d.href('Editorial · 2019',source('1478929919830835'));d.href('Editorial · 2024',source('14789299241292570'))
 d.href('Public engagement record','/engagement/')
for title,k in titles:
 d=Document('cv/'+k+'.pdf',title+' | Steve Pickering')
 if k=='profile':cover(d);second(d)
 else:narrative(d)
 if k=='academic':
  d.start('Career history','Academic appointments')
  for when,what in career['appointments']:d.text(when+'   '+what,11,after=7)
  d.h('Academic leadership')
  for when,what in career['leadership']:d.text(when+'   '+what,10,after=7)
  d.h('Earlier professional experience');d.text(career['digital'],10)
  d.start('Research leadership','Grants and awards')
  d.text(funding,11,after=20)
  for when,what,role in career['grants']:
   d.text(when+'   '+what,12,'Bold',teal,after=5);d.text(role,10.5,after=15)
  d.start('Academic citizenship','Service and recognition')
  for label,key in [('Professional responsibilities','service'),('Prizes','awards')]:
   d.h(label)
   for when,what in career[key]:d.text(when+'   '+what,11,after=9)
  d.h('Teaching qualifications')
  d.text('University of Amsterdam, BKO (2024). Fellow of the Higher Education Academy (2018). Lancaster University, Postgraduate Certificate of Achievement in Learning and Teaching in Higher Education (2009) and Associate Teacher Programme (2008).')
  for label,kinds in [('Journal articles',['article']),('Books and chapters',['book','chapter']),('Editorials and reviews',['editorial','review']),('Data and software',['data','software']),('Media and public writing',['media']),('Policy and evidence',['impact'])]:
   def begin():
    d.start('Selected public record   /   Linked sources',label)
    d.text('Titles link to the original records. Media entries include coverage and commentary.' if 'media' in kinds else 'Titles link to the original records. This list reflects the website catalogue.',9,colour=teal)
   begin()
   for p in pubs:
    if p['kind'] not in kinds:continue
    line='  ·  '.join(filter(None,[p['year'],p['outlet'],p['by']]))
    cost=len(simpleSplit(line,'Sans',9,W-92))*13+len(simpleSplit(p['title'],'Bold',10,W-92))*15+18
    if d.y-cost<58:begin()
    d.text(line,9,'Sans',bronze,after=2);d.text(p['title'],10,'Bold',ink,p['url'],after=12)
 d.save()
