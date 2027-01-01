"""Local development server with optional Ollama retrieval. Not a public production API."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json, os, re, urllib.request
ROOT=Path(__file__).resolve().parent
PLACES=json.loads((ROOT/'places.json').read_text())
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def do_POST(self):
        if self.path!='/api/live/ask': return self.send_error(404)
        if self.headers.get('Origin') not in (None,'http://localhost:8080','http://127.0.0.1:8080'): return self.send_error(403)
        try:
            size=int(self.headers.get('Content-Length',0))
            if not 0<size<=4096: return self.send_error(413)
            q=json.loads(self.rfile.read(size))['question']
            if not isinstance(q,str) or not 0<len(q)<=1000: return self.send_error(400)
            terms=set(re.findall(r'\w{3,}',q.lower()))-{'the','and','what','which','show','all','are','tell','about'}
            ranked=sorted(PLACES,key=lambda p:sum(t in (' '.join(str(p[k]) for k in ('name','state','category','note'))).lower() for t in terms),reverse=True)[:8]
            context='\n'.join(f"Atlas #{p['id']}: {p['name']}, {p['state']}: {p['note']}" for p in ranked)
            payload={'model':os.getenv('OLLAMA_MODEL','llama3.2'),'prompt':f'Answer only using the following approximate starter records. Cite Atlas IDs, distinguish uncertainty and say when evidence is insufficient. Records:\n{context}\nQuestion: {q}','stream':False}
            req=urllib.request.Request('http://127.0.0.1:11434/api/generate',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
            with urllib.request.urlopen(req,timeout=60) as r: answer=json.load(r)['response']
            raw=json.dumps({'answer':answer}).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
        except Exception: self.send_error(503,'Local AI unavailable or invalid request')
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',8080),Handler).serve_forever()
