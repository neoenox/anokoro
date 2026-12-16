#!/usr/bin/env bash
# Ask Studio に短い戦略質問を投げ、ARIAツリーから回答を抜く（1呼び出し完結）
set -uo pipefail
PY="C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe"
PROMPT="E:/syowa/anokoro/ask_prompt_short.txt"
OUT="E:/syowa/anokoro/ask_answer.txt"

if [ "$(bsk status 2>&1 | grep -oE 'browsers connected  [0-9]+' | grep -oE '[0-9]+')" = "0" ]; then
  powershell -NoProfile -Command "Start-Process chrome -ArgumentList '--profile-directory=Default'" >/dev/null 2>&1
  for i in 1 2 3 4 5 6 7 8; do sleep 8; n=$(bsk status 2>&1 | grep -oE 'browsers connected  [0-9]+' | grep -oE '[0-9]+'); [ "$n" != "0" ] && break; done
fi
ID=$(bsk browsers --json 2>&1 | grep -oE '"instance_id": "[^"]*"' | head -1 | sed 's/.*"\([^"]*\)"$/\1/')
echo "browser=$ID"
SID=$(bsk session start --scope askauto2 --browser "$ID" --agent-name pi --name askauto2 --json 2>&1 | grep -oE '"session_id": "[^"]*"' | grep -oE '[a-z0-9]{3,}"$' | tr -d '"')
echo "sid=$SID"
bsk open "https://www.google.com/ai/" --session "$SID" --quiet >/dev/null 2>&1
sleep 8

REF=$(bsk sync --session "$SID" 2>&1 | grep -oE '@e[0-9]+ textbox "質問する"' | grep -oE '@e[0-9]+' | head -1)
echo "ref=$REF"
[ -z "$REF" ] && { echo "no textbox"; exit 1; }
bsk step --session "$SID" --action click --params "{\"ref\":\"$REF\"}" --quiet >/dev/null 2>&1
sleep 1
PARAMS=$("$PY" -c "import json;print(json.dumps({'ref':'$REF','value':open('$PROMPT',encoding='utf-8').read()},ensure_ascii=False))")
bsk step --session "$SID" --action fill --params "$PARAMS" --quiet >/dev/null 2>&1
sleep 2
STATE=$(bsk sync --session "$SID" 2>&1 | grep -oE 'textbox "質問する" \[[a-z]+\]' | head -1)
echo "state=$STATE"
SEND=$(bsk sync --session "$SID" 2>&1 | grep -oE '@e[0-9]+ button "送信"' | grep -oE '@e[0-9]+' | head -1)
echo "send=$SEND"
[ -z "$SEND" ] && { echo "no send button"; exit 1; }
bsk step --session "$SID" --action click --params "{\"ref\":\"$SEND\"}" --quiet >/dev/null 2>&1

for i in 1 2 3 4 5; do
  sleep 25
  bsk sync --session "$SID" > C:/Users/neoen/AppData/Local/Temp/tree.txt 2>&1
  n=$(grep -c "AI モードの回答" C:/Users/neoen/AppData/Local/Temp/tree.txt || true)
  echo "poll $i markers=$n size=$(wc -c < C:/Users/neoen/AppData/Local/Temp/tree.txt)"
  [ "$n" -gt 0 ] && break
done

"$PY" - "$OUT" <<'EOF'
import re,sys
src='C:/Users/neoen/AppData/Local/Temp/tree.txt'
out=sys.argv[1]
t=open(src,encoding='utf-8',errors='replace').read()
open(out,'w',encoding='utf-8').write(t)
lines=[l.rstrip() for l in t.split('\n') if l.strip()]
print('lines',len(lines))
EOF
bsk close --session "$SID" --quiet >/dev/null 2>&1
echo done
