# Per-beat table for research/25: clock (from the real Kokoro render) | narration | tier | marker | source | visual.
import re, sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import tts_prep_kokoro as K
lex = K.load_lexicon(os.path.join(os.path.dirname(HERE), 'kokoro_lexicon.json'))
TITLE_CARD = 4.0
raw = open(os.path.join(HERE, 'full_script.md'), encoding='utf-8').read()
raw = re.sub(r"^<!--.*?-->", "", raw, count=1, flags=re.S)
marks = [json.load(open(os.path.join(HERE, 'kokoro_render', f'part{i:02d}_marks.json'))) for i in range(12)]
# chapter offsets
offs = []; t = 0.0
for i, m in enumerate(marks):
    offs.append(t); t += m['duration_s']
    if i == 0: t += TITLE_CARD
total = t
ci = -1; seg = 0; shot = ''; out = []; heads = []
fmt = lambda x: f"{int(x//60)}:{int(x%60):02d}"
for ln in raw.splitlines():
    s = ln.strip()
    if not s: continue
    if s.startswith('## '):
        title = s[3:]
        if 'TITLE CARD' in title:
            out.append(f"\n**{title}** (starts {fmt(offs[1]-TITLE_CARD)}, 4 s, no voice)\n"); continue
        ci += 1; seg = 0
        heads.append((title, offs[ci]))
        out.append(f"\n**{title}** (starts {fmt(offs[ci])} in the Kokoro render)\n\n| Clock | Narration | Tier | Marker | Source (doc ¶ / page) | Visual |\n|---|---|---|---|---|---|"); continue
    if s.startswith('<!-- mode'): continue
    m = re.match(r'\[SILENCE (\d+)s\]', s)
    if m: out.append(f"| | *[SILENCE {m.group(1)} s, cut in the edit]* | | | | |"); continue
    if s.startswith('[SHOT:'): shot = s[6:-1].strip(); continue
    if s.startswith('['):
        if ci >= 0: out.append(f"| | *{s.strip('[]').replace('|','/')}* | | | | |")
        continue
    src = '; '.join(x.strip() for x in re.findall(r'<!--(.*?)-->', s)).replace('src:', '').strip()
    body = re.sub(r'<!--.*?-->', '', s).strip()
    tiers = ''.join(re.findall(r'\{([RACI])\}', body)) or '—'
    mk = ' '.join(re.findall(r'⟲|◆|▲|[?!]P\d', body))
    sp = re.sub(K.MARK, ' ', body); sp = re.sub(r'\s+', ' ', sp).strip()
    n = len(K.segments(sp, lex, []))
    start = offs[ci] + marks[ci]['marks'][seg]['start']; seg += n
    vo = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '·', re.sub(K.MARK, '', body))).strip()
    out.append(f"| {fmt(start)} | {vo.replace('|','/')} | {tiers} | {mk} | {src.replace('|','/') or '—'} | {shot.replace('|','/') if shot else '↑ same shot'} |")
    shot = ''
open(os.path.join(HERE, 'table_kokoro.md'), 'w').write('\n'.join(out))
json.dump({"total_s": round(total, 1), "chapters": [{"title": h, "start_s": round(o, 1)} for h, o in heads]},
          open(os.path.join(HERE, 'kokoro_timeline.json'), 'w'), indent=1)
print('total', fmt(total), round(total, 1))
for h, o in heads: print(fmt(o), round(100*o/total, 1), '%', h)
