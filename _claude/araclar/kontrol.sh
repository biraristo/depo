#!/bin/bash
# Kullanım: kontrol.sh <slug>  — _claude/is/<slug>/<slug>.json için tam denetim + katkı listesi
A="$(cd "$(dirname "$0")" && pwd)"; IS="${GAS_IS:-$A/../is}"; S=$1
python3 "$A/tekdenetle.py" "$IS/$S/$S.json"
python3 -c "
import json,re,sys;j=json.load(open(sys.argv[1]))
print(j['madde_seviyesi'],j['sablon_tipi'],'|',j['vefat'][:90]); print('adaş:',[a['ad'][:35] for a in j['adas_uyarisi']])
for k in j['katkilar']:
  t=k['metin']; flag=bool(re.search(r'içeriği[^.]{0,60}(bildirilmez|belirtilmez|bilinmiyor|özetlemez)|yalnız(ca)? (adı|başlığı)',t))
  print(('!! ' if flag else '   ')+str(k['no']),k['baslik'][:75],'|',k['gas'])" "$IS/$S/$S.json"
