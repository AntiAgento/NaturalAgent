from pathlib import Path
import tiktoken,sys
root=Path(__file__).resolve().parents[1]
new=root/'skills/natural-agent'
def count(enc,path):
 return len(enc.encode(path.read_text(encoding="utf-8").replace("\r\n","\n")))
for name in ['o200k_base','cl100k_base']:
 e=tiktoken.get_encoding(name)
 print(name)
 folders=[new]
 if len(sys.argv)>1: folders.insert(0,Path(sys.argv[1]))
 for folder in folders:
  sizes={p.name:count(e,p) for p in sorted(folder.rglob('*.md'))}
  print(folder.name,sizes,'sum',sum(sizes.values()))
 for lang in ['ru','en']:
  print(lang,count(e,root/'evals'/('sample.'+lang+'.txt')))
