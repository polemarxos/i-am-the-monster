import librosa,sys,json,re,unicodedata,difflib
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8',cpu_threads=2)
L={l['id']:l['el'] for l in json.load(open('lines.json'))+json.load(open('lines2.json'))+json.load(open('lines3.json'))}
N=lambda s:re.sub(r'[^α-ω ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower())if not unicodedata.combining(c)).replace('ς','σ')).split()
for f in sys.argv[1:]:
    i=re.search(r'([a-z]{3,4}\d\d)',f).group(1);t=' '.join(s.text for s in m.transcribe(librosa.load(f,sr=16000)[0],language='el',beam_size=3)[0]);print(f,round(difflib.SequenceMatcher(None,' '.join(N(t)),' '.join(N(L[i]))).ratio(),2),'|',L[i],'|',t,flush=True)
