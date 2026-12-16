import json,urllib.request,pathlib
p=pathlib.Path(r"E:\FreeVideo\runtime\FreeVideo-engine\agent\token")
print("token_exists", p.exists())
if p.exists():
    tok=p.read_text().strip()
    try:
        req=urllib.request.Request("http://127.0.0.1:8188/freevideo/agent/v1/jobs",headers={"Authorization":"Bearer "+tok})
        print(urllib.request.urlopen(req,timeout=10).read().decode()[:1200])
    except Exception as e:
        print("api_error",repr(e))
