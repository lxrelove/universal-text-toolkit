import re, collections, unicodedata
STOP=set('il lo la i gli le un uno una di a da in con su per tra fra e o ma che non si più anche come'.split())
def clean(t): return re.sub(r'\s+',' ',t).strip()
def words(t): return re.findall(r"[A-Za-zÀ-ÿ']+",t.lower())
def summary(t,n=2):
 s=re.split(r'(?<=[.!?])\s+',clean(t)); return ' '.join(s[:n])
def keywords(t,n=8): return [w for w,c in collections.Counter(words(t)).most_common(50) if w not in STOP and len(w)>3][:n]
def readability(t):
 w=words(t); s=max(1,len(re.split(r'[.!?]',t))-1); return round(206.835-1.015*(len(w)/s)-84.6*(sum(len(x) for x in w)/max(1,len(w))),1)
def formal(t): return clean(t).replace('ciao','Buongiorno').replace('grazie mille','La ringrazio')
def informal(t): return clean(t).replace('Buongiorno','Ciao').replace('La ringrazio','grazie mille')
def title_case(t): return clean(t).title()
def slug(t): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()).strip('-')
def hashtags(t): return ['#'+k for k in keywords(t,5)]
def questions(t): return [f'Che cosa significa {k}?' for k in keywords(t,5)]
def flashcards(t): return [{'front':k,'back':summary(t,1)} for k in keywords(t,5)]
def sentiment(t):
 pos=sum(t.lower().count(w) for w in ['bello','ottimo','grazie','felice','bene']); neg=sum(t.lower().count(w) for w in ['brutto','male','problema','errore','triste']); return 'positivo' if pos>neg else 'negativo' if neg>pos else 'neutro'
def stats(t): return {'parole':len(words(t)),'caratteri':len(t),'frasi':max(1,len(re.split(r'[.!?]',t))-1),'leggibilita':readability(t)}
def bullet_points(t): return ['• '+s for s in re.split(r'(?<=[.!?])\s+',clean(t)) if s]
def outline(t): return [f'{i+1}. {k.title()}' for i,k in enumerate(keywords(t,6))]
def email_draft(t): return f'Buongiorno,\n\n{clean(t)}\n\nCordiali saluti'
def social_post(t): return summary(t,1)+' '+' '.join(hashtags(t))
def quiz(t): return [{'domanda':q,'risposta':summary(t,1)} for q in questions(t)]
def entities(t): return sorted(set(re.findall(r'\b[A-Z][a-zÀ-ÿ]+\b',t)))
def language_hint(t): return 'italiano' if any(w in words(t) for w in STOP) else 'sconosciuta'
def analyze(t): return {'riassunto':summary(t),'parole_chiave':keywords(t),'statistiche':stats(t),'sentimento':sentiment(t),'hashtag':hashtags(t),'domande':questions(t),'flashcard':flashcards(t),'scaletta':outline(t),'entita':entities(t),'lingua':language_hint(t)}
