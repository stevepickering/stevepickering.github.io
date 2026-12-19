"""Generate and run self-contained pdfLaTeX CVs. Keep OT1 Computer Modern."""
from pathlib import Path
import subprocess,os,re
from tempfile import TemporaryDirectory
from urllib.parse import urljoin

SPECIAL={'&':r'\&','%':r'\%','#':r'\#','_':r'\_','$':r'\$','{':r'\{','}':r'\}',
         '–':'--','—':'---','“':chr(96)*2,'”':"''",'’':"'",'‘':chr(96),
         '·':r'\(\cdot\)','€':'EUR~','£':'GBP~','¥':'JPY~','Ø':r'\O{}'}
def tex(s):return ''.join(SPECIAL.get(c,c) for c in s)
def href(u,t):
 u=urljoin('https://stevepickering.net/',u).replace('%',r'\%').replace('#',r'\#')
 return r'\href{'+u+'}{'+tex(t)+'}'
class CV:
 def __init__(self,key,title,stamp):
  self.key=key
  self.stamp=stamp
  self.lines=[r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=26mm,top=28mm,bottom=28mm,headheight=15pt]{geometry}
\usepackage{fancyhdr}
\usepackage[colorlinks=true,urlcolor=black,linkcolor=black,bookmarksopen=true]{hyperref}
\input{glyphtounicode}
\pdfgentounicode=1
\pdfinfoomitdate=1
\pdftrailerid{}
\hypersetup{pdfauthor={Steven David Pickering},pdftitle={"""+tex(title)+r"""},pdfsubject={Academic curriculum vitae}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\linespread{1.06}
\setlength{\emergencystretch}{2em}
\raggedbottom
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\scshape Steven David Pickering}
\fancyhead[R]{\small\itshape University of Amsterdam}
\fancyfoot[L]{\small\href{https://stevepickering.net/}{stevepickering.net}}
\fancyfoot[C]{\thepage}
\fancyfoot[R]{\small """+tex(stamp)+r"""}
\newcommand{\cvlink}[2]{\par{\small\itshape\href{#1}{#2\,\(\nearrow\)}\par}}
\begin{document}
"""]
  self.n=0
 def start(self,k,title):
  self.n+=1
  if self.n==2:self.lines.append(r'\vfill\begin{center}\footnotesize Typeset in \LaTeX\end{center}')
  if self.n==1:
   self.lines.append(r"""\thispagestyle{plain}
\begin{center}
{\LARGE\bfseries Steven David Pickering\par}
{\large """+{'profile':'Professional profile','narrative':'Narrative curriculum vitae','academic':'Curriculum vitae'}[self.key]+r"""\par}
University of Amsterdam \quad """+r'\textit{'+tex(self.stamp)+r"""}\par
\href{mailto:s.d.pickering@uva.nl}{s.d.pickering@uva.nl}\quad
\href{https://stevepickering.net/}{stevepickering.net}
\end{center}
\medskip""")
  else:
   self.lines.append(r'\clearpage'+'\n'+r'{\small\scshape '+tex(k)+r'\par}\section*{'+tex(title)+'}')
 def text(self,t,size=11,font='',colour=None,url=None,after=10):
  if self.n==1 and size==15:
   self.lines.append(r'\begin{center}\large\itshape Assistant Professor of Political Science\\Programme Director, BSc Computational Social Science\end{center}')
   return
  value=href(url,t) if url else tex(t)
  style=r'\large\itshape ' if size>=13 else (r'\bfseries ' if font=='Bold' else '')
  self.lines.append('{'+style+value+r'\par}')
 def h(self,t):self.lines.append(r'\subsection*{'+tex(t)+'}')
 def href(self,t,url):self.lines.append(href(url,t).replace(r'\href',r'\cvlink',1))
 def records(self,label,group):
  self.lines.append(r'\section*{'+tex(label)+'}')
  self.lines.append(r'{\small\itshape '+('Includes interviews, independent coverage and authored commentary. ' if label.startswith('Media') else '')+r'Titles link to the original records.\par}')
  self.lines.append(r'\begin{enumerate}\setlength{\itemsep}{4pt}\setlength{\parsep}{0pt}')
  for p in group:
   line=' '.join(filter(None,[p['by'], '('+p['year']+').']))
   if re.fullmatch(r'\d{4}-\d\d-\d\d',p['by']):
    from datetime import date
    line=date.fromisoformat(p['by']).strftime('%d %B %Y').lstrip('0')+'.'
   ending='' if p['title'].endswith(('.','?','!')) else '.'
   self.lines.append(r'\item\begin{minipage}[t]{\linewidth}\small '+tex(line)+' '+href(p['url'],p['title'])+ending+r'\enspace\emph{'+tex(p['outlet'])+r'}.\end{minipage}')
  self.lines.append(r'\end{enumerate}')
 def save(self):
  self.lines.append(r'\end{document}')
  filename=self.key+'.tex'
  source='\n'.join(self.lines)+'\n'
  with TemporaryDirectory() as td:
   tmp=Path(td)
   (tmp/filename).write_text(source)
   for _ in range(2):
    run=subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode',filename],cwd=td,env={**os.environ,'SOURCE_DATE_EPOCH':'1796083200'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if run.returncode:raise RuntimeError(run.stdout[-1100:])
   print(filename,[x for x in run.stdout.splitlines() if 'Overfull' in x or 'Output written' in x])
   (Path('cv')/filename).write_text(source)
   (Path('cv')/(self.key+'.pdf')).write_bytes((tmp/(self.key+'.pdf')).read_bytes())
