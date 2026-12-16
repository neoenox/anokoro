#!/usr/bin/env bash
# Ask Studio へ戦略質問を投げ、回答をテキストで取り出す（1セッションで完結）
set -uo pipefail

PROMPT_FILE="E:/syowa/anokoro/ask_prompt.txt"
OUT_FILE="E:/syowa/anokoro/ask_answer.txt"

ID=$(bsk browsers --json 2>&1 | grep -oE '"instance_id": "[^"]*"' | head -1 | sed 's/.*"\([^"]*\)"$/\1/')
SID=$(bsk session start --scope askauto --browser "$ID" --agent-name pi --name askauto --json 2>&1 | grep -oE '"session_id": "[^"]*"' | grep -oE '[a-z0-9]{3,}"$' | tr -d '"')
echo "sid=$SID"
bsk open "https://www.google.com/ai/" --session "$SID" --quiet >/dev/null 2>&1
sleep 8

REF=$(bsk sync --session "$SID" 2>&1 | grep -oE '@e[0-9]+ textbox "質問する"' | grep -oE '@e[0-9]+' | head -1)
echo "ref=$REF"
python_bin="C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe"
PARAMS=$("$python_bin" -c "import json,sys; print(json.dumps({'ref':sys.argv[1],'value':open(sys.argv[2],encoding='utf-8').read()}, ensure_ascii=False))" "$REF" "$PROMPT_FILE")
bsk step --session "$SID" --action fill --params "$PARAMS" --quiet >/dev/null 2>&1
sleep 2
SEND=$(bsk sync --session "$SID" 2>&1 | grep -oE '@e[0-9]+ button "送信"' | grep -oE '@e[0-9]+' | head -1)
echo "send=$SEND"
bsk step --session "$SID" --action click --params "{\"ref\":\"$SEND\"}" --quiet >/dev/null 2>&1

for i in 1 2 3 4 5 6 7 8; do
  sleep 20
  bsk get-html --session "$SID" > C:/Users/neoen/AppData/Local/Temp/ask.html 2>/dev/null
  n=$("$python_bin" -c "
import re,html
try:
    h=open('C:/Users/neoen/AppData/Local/Temp/ask.html',encoding='utf-8',errors='replace').read()
except Exception:
    print(0); raise SystemExit
h=re.sub(r'<script.*?</script>','',h,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>','\n',h))
print(len([l for l in t.split('\n') if l.strip()]))
")
  echo "poll $i lines=$n"
  if [ "$n" -gt 40 ]; then break; fi
done

"$python_bin" -c "
import re,html,sys
h=open('C:/Users/neoen/AppData/Local/Temp/ask.html',encoding='utf-8',errors='replace').read()
h=re.sub(r'<script.*?</script>','',h,flags=re.S)
h=re.sub(r'<style.*?</style>','',h,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>','\n',h))
lines=[l.strip() for l in t.split('\n') if l.strip()]
open(r'$OUT_FILE','w',encoding='utf-8').write('\n'.join(lines))
print('wrote', len(lines))
"
bsk close --session "$SID" --quiet >/dev/null 2>&1
tail -5 "$OUT_FILE"
