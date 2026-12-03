# SHA-256 hands (v0, 2026-12-03). usage: bash sha256_check.sh "MESSAGE" [RECORDED16HEX]  -> I-13 digest vs Python's
A=$(cd "$(dirname "$0")" && pwd); cd "$A"; B=${I13:-$A/../../target/release/i13}; W=$(mktemp -d)
python3 - "$1" "${2:-0000000000000000}" > $W/h.i13 <<'PY'
import sys
m=sys.argv[1].encode();r=sys.argv[2]
print("I LEN <- %d\nI M <- [%s]\nI REC0 <- %d\nI REC1 <- %d"%(len(m),', '.join(map(str,m)) or '0',int(r[:8],16),int(r[8:16],16)))
PY
{ cat $W/h.i13; cat sha256.i13; } > $W/s.i13
OUT=$($B run $W/s.i13 2>&1 | grep -E "^(D[0-7]|K0|K63|PRIME64|CHAIN_MATCH) = |rror|RUN" | sed 's/ · peak.*//')
python3 - "$1" "$OUT" <<'PY'
import sys,hashlib,re
o=sys.argv[2];d=[int(float(re.search(r'D%d = ([0-9.e+]+)'%k,o).group(1))) for k in range(8)] if 'D7' in o else None
want=hashlib.sha256(sys.argv[1].encode()).hexdigest()
got=''.join('%08x'%x for x in d) if d else 'NONE'
print('I-13 :',got);print('python:',want);print('AGREE' if got==want else 'DISAGREE', '|', ' '.join(l for l in o.split('\n') if re.match(r'(K0|K63|PRIME64|CHAIN_MATCH|RUN)',l)))
PY
