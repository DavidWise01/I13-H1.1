r"""comment_lint (slope_k v0+1, 2026-12-10): refuse code swallowed by a mid-line '#' comment.
A '#' put in the middle of a line silently turns everything after it into comment. Three times an edit appended a comment
before '; more code' on the same line (ring_wide/wide.py s.vm=0, closing_check.py sec=, sk.py src=). Each time the lost
statement only showed up when something crashed.
Flags an inline comment (one with code before it on its line; found with tokenize, so a '#' inside a string never counts) whose text, after a ';', starts like a statement:
a name or dotted name followed by '=' (not '=='), an augmented operator ('+=' ...), '.', '(' or '['.
Usage: python3 comment_lint.py [--staged] FILE...   (--staged reads each file from the git index)
Output: one '// FLAG path:line: text' per hit, then FILES = n, FLAGS = n. Exit 1 if any flag."""
import sys,re,io,tokenize,subprocess
PAT=re.compile(r';\s*[A-Za-z_][A-Za-z_0-9]*(?:\.[A-Za-z_][A-Za-z_0-9]*)*\s*(?:=(?!=)|[-+*/%&|^@]=|//=|\*\*=|>>=|<<=|\.|\(|\[)')
def text(p,staged):
    if not staged: return open(p,encoding='utf-8',errors='replace').read()
    r=subprocess.run(['git','show',':'+p],capture_output=True,text=True); return r.stdout if r.returncode==0 else None
def flags(src):
    out=[]; code=set()
    # L1b: only an inline comment can swallow code (a code token earlier on the same line); whole-line comments are skipped
    try:
        for t in tokenize.generate_tokens(io.StringIO(src).readline):
            if t.type in (tokenize.NL,tokenize.NEWLINE,tokenize.INDENT,tokenize.DEDENT,tokenize.ENDMARKER): continue
            if t.type==tokenize.COMMENT:
                if t.start[0] in code and PAT.search(t.string): out.append((t.start[0],t.string.strip()))
            else: code.update(range(t.start[0],t.end[0]+1))
    except (tokenize.TokenError,IndentationError,SyntaxError): pass
    return out
if __name__=='__main__':
    staged='--staged' in sys.argv; files=[a for a in sys.argv[1:] if a!='--staged']; nf=nfl=0
    for p in files:
        s=text(p,staged)
        if s is None: continue
        nf+=1
        for ln,c in flags(s): nfl+=1; print(f'// FLAG {p}:{ln}: {c[:120]}')
    print(f'FILES = {nf}\nFLAGS = {nfl}'); sys.exit(1 if nfl else 0)
