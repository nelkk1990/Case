h=$1
x=$(curl -s https://api.fxtwitter.com/$h | python3 -c "import sys,json
try:
  d=json.load(sys.stdin); u=d.get('user'); print('TAKEN(%s followers)'%u['followers'] if u else 'free?')
except Exception: print('free?')")
for i in 1 2 3; do t=$(curl -s -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36" "https://www.tiktok.com/@$h" | grep -o '"statusCode":[0-9]*' | head -1); [ -n "$t" ] && break; sleep 2; done
case "$t" in *10221*) tt=free?;; *:0) tt=TAKEN;; *) tt=unknown;; esac
echo "$h | X: $x | TikTok: $tt"
