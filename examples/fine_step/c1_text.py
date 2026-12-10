"""fine_step v0+1 C1: limiter-off text checks. (a) wide.lib(*args) for the 4 argument sets in wide_limiter/lib_hash_before.json still
hashes to the stored sha256; (b) the fine-grid call lib(15, 64, 0.01, 0.0166) equals lib(..., lim='central'); (c) that text has no madv( or marg(.
Text comparison only, no numbers computed, so nothing runs in I-13."""
import sys,json,hashlib; sys.path.insert(0,'../ring_wide'); import wide
h=json.load(open('../wide_limiter/lib_hash_before.json'))
same=sum(hashlib.sha256(wide.lib(*eval(k)).encode()).hexdigest()==v for k,v in h.items())
a=wide.lib(15,64,0.01,0.0166); b=wide.lib(15,64,0.01,0.0166,lim='central')
print(f'C1A_IDENTICAL = {same}\nC1A_OF = {len(h)}\nC1B_SAME = {int(a==b)}\nC1C_MADV = {a.count("madv(")}\nC1C_MARG = {a.count("marg(")}')
