#!/usr/bin/env bash
# Ask Studio: JSでtextareaへ流し込み→送信→回答をツリーから取得（1呼び出し完結）
set -uo pipefail
PY="C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe"
PROMPT="E:/syowa/anokoro/ask_prompt_today.txt"
TREE="C:/Users/neoen/AppData/Local/Temp/tree.txt"

if [ "$(bsk status 2>&1 | grep -oE 'browsers connected  [0-9]+' | grep -oE '[0-9]+')" = "0" ]; then
  powershell -NoProfile -Command "Start-Process chrome -ArgumentList '--profile-directory=Default'" >/dev/null 2>&1
  for i in 1 2 3 4 5 6 7 8; do sleep 8; n=$(bsk status 2>&1 | grep -oE 'browsers connected  [0-9]+' | grep -oE '[0-9]+'); [ "$n" != "0" ] && break; done
fi
ID=$(bsk browsers --json 2>&1 | grep -oE '"instance_id": "[^"]*"' | head -1 | sed 's/.*"\([^"]*\)"$/\1/')
SID=$(bsk session start --scope askday --browser "$ID" --agent-name pi --name askday --json 2>&1 | grep -oE '"session_id": "[^"]*"' | grep -oE '[a-z0-9]{3,}"$' | tr -d '"')
echo "sid=$SID"
bsk open "https://www.google.com/ai/" --session "$SID" --quiet >/dev/null 2>&1
sleep 9

# JSで textarea に流し込む（fillが効かないため）
"$PY" - <<'PYEOF'
import json
txt=open('E:/syowa/anokoro/ask_prompt_today.txt',encoding='utf-8').read()
js=("(()=>{const t=[...document.querySelectorAll('textarea')].filter(e=>e.offsetParent!==null)[0];"
    "const s=Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype,'value').set;"
    "s.call(t,%s);t.dispatchEvent(new Event('input',{bubbles:true}));return t.value.length})()") % json.dumps(txt)
open('C:/Users/neoen/AppData/Local/Temp/setval.js','w',encoding='utf-8').write(js)
PYEOF
JS=$(cat C:/Users/neoen/AppData/Local/Temp/setval.js)
bsk evaluate --session "$SID" --unverified --quiet "$JS" >/dev/null 2>&1
sleep 2
SEND=$(bsk sync --session "$SID" 2>&1 | grep -oE '@e[0-9]+ button "送信"' | grep -oE '@e[0-9]+' | head -1)
echo "send=$SEND"
[ -z "$SEND" ] && { echo "NO_SEND"; bsk close --session "$SID" --quiet >/dev/null 2>&1; exit 1; }
bsk step --session "$SID" --action click --params "{\"ref\":\"$SEND\"}" --quiet >/dev/null 2>&1

for i in 1 2 3 4 5 6; do
  sleep 22
  bsk sync --session "$SID" > "$TREE" 2>&1
  n=$(grep -c "AI モードの回答" "$TREE" || true)
  sz=$(wc -c < "$TREE")
  echo "poll $i markers=$n size=$sz"
  [ "$n" -gt 0 ] && [ "$sz" -gt 3000 ] && break
done
bsk close --session "$SID" --quiet >/dev/null 2>&1
echo done
