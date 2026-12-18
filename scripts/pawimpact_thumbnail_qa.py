"""Reproduce thumbnail evaluation with Pillow and an already running local Ollama model."""
import base64
import hashlib
import http.client
import io
import json
from pathlib import Path
import time
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]/"deliverables/pawimpact-v2"
EXPECTED={"maple":"dog","juniper":"cat","olive":"cat","bean":"dog","sunny":"dog","empty":"other"}
MODEL="qwen2.5vl:7b"


def api(port,path,data=None):
    connection=http.client.HTTPConnection("127.0.0.1",port,timeout=12)
    try:
        connection.request("POST" if data else "GET","/api/"+path,json.dumps(data) if data else None,
                           {"Content-Type":"application/json"})
        response=connection.getresponse()
        if response.status!=200:
            raise RuntimeError("local inference unavailable")
        return json.loads(response.read(131072))
    finally:
        connection.close()


def evaluate(port=11434,digest=None):
    loaded=next((m for m in api(port,"ps")["models"] if m["name"]==MODEL),None)
    if not loaded or (digest and loaded["digest"]!=digest):
        raise RuntimeError("expected model is not resident")
    labels=json.loads((ROOT/"vision.js").read_text().split("=",1)[1].strip().rstrip(";"))
    start=time.monotonic()
    records=[]
    for key,expected in EXPECTED.items():
        if time.monotonic()-start>55:
            raise TimeoutError("evaluation budget")
        if key=="empty":
            image=Image.new("RGB",(128,128),"gray")
        else:
            path=ROOT/(key+".webp")
            if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest()!=labels[key]["sha256"]:
                raise ValueError("portrait differs from approved input")
            with Image.open(path) as photo:
                image=photo.convert("L").convert("RGB").resize((128,128))
        buf=io.BytesIO()
        image.save(buf,"JPEG",quality=50)
        msg=dict(role="user",content="Classify this image as dog, cat or other. No animal means other. Answer one word.",
                 images=[base64.b64encode(buf.getvalue()).decode()])
        tic=time.monotonic()
        reply=api(port,"chat",dict(model=MODEL,messages=[msg],stream=False,
                                  options=dict(num_ctx=loaded["context_length"],temperature=0,num_predict=12)))
        answer=reply["message"]["content"].strip(" .\n").lower()
        if not reply.get("done") or reply.get("done_reason")=="length" or answer not in ("dog","cat","other"):
            answer="unclassified"
        records.append(dict(case=key,expected=expected,predicted=answer,seconds=round(time.monotonic()-tic,3)))
    return dict(model=MODEL,digest=loaded["digest"],cases=records,seconds=round(time.monotonic()-start,3))


if __name__=="__main__":
    import sys
    if len(sys.argv)==1:
        print(json.dumps(evaluate(),indent=2))
