"""w5_index_gen: rebuild THE INDEX's World V section from world5/i13.json, in THE INDEX's own markup.
Room headers (title, blurb, colour) are kept from the current block; only the entries and counts are regenerated.
Usage: w5_index_gen.py THE_INDEX.html i13.json OUT.html [N]   (N = use only the first N register entries; the control)"""
import sys,json,re,html
ix,reg,out=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else None
s=open(ix,encoding='utf-8').read(); d=json.load(open(reg,encoding='utf-8'))
a=s.find('<section class="world w5"'); b=s.find('</section>',a)+len('</section>'); blk=s[a:b]
sp=d['spheres'][:N] if N else d['spheres']
esc=lambda t: html.escape(t,quote=True).replace('&#x27;','&#x27;')
def entry(x):
    ds=' '.join([x['slug'],x['title'].lower(),x.get('kicker','').lower(),x.get('source','').lower(),'i13 cortex galaxiton'])
    return f'<a class="sph" href="{x["url"]}" data-s="{esc(ds)}">{esc(x["title"])}</a>'
new=blk
for r in d['rooms']:
    ents=[x for x in sp if x['room']==r['key']]
    pat=re.compile(r'(<b class="dt">'+re.escape(r['name'])+r'</b>.*?<span class="dn">)(\d+)(</span></summary><div class="sphs">)(.*?)(</div></details>)',re.S)
    m=pat.search(new)
    if not m:  # a room the index has never shown: add its block after the last room, in the same markup
        blurb=esc(r.get('blurb','')); acc=r.get('accent','#94a3b8')
        block=(f'<details class="dom" style="--dc:{acc}"><summary><span class="ddot"></span><b class="dt">{esc(r["name"])}</b><span class="dsub">{blurb}</span>'
               '<a class="dlink" href="https://davidwise01.github.io/ud0/world5/" title="open the domain page" onclick="event.stopPropagation()">open &#8599;</a>'
               '<span class="dn">0</span></summary><div class="sphs"></div></details>')
        k=new.rindex('</details>')+len('</details>'); new=new[:k]+block+new[k:]; m=pat.search(new); assert m, r['name']
    new=new[:m.start()]+m.group(1)+str(len(ents))+m.group(3)+''.join(entry(x) for x in ents)+m.group(5)+new[m.end():]
old_n=len(re.findall(r'<a class="sph"',blk)); n=len(sp)
new=re.sub(r'<span class="wcount">\d+ spheres',f'<span class="wcount">{n} spheres',new)
new=re.sub(r'(<span class="apc">5 rooms &middot; )\d+',rf'\g<1>{n}',new)
t=s[:a]+new+s[b:]
if n!=old_n:  # shift the corpus totals by the change in World V entries (works for any current total)
    shift=lambda v: f"{int(v.replace(',',''))+n-old_n:,}"
    t=re.sub(r'(\d[\d,]*)( spheres \+ 8 stewards)',lambda m: shift(m.group(1))+m.group(2),t)
    t=re.sub(r'<b>(\d[\d,]*)</b>( spheres \+ 8 stewards)',lambda m: '<b>'+shift(m.group(1))+'</b>'+m.group(2),t)
    t=re.sub(r'(\d[\d,]*)( spheres &mdash; name, domain)',lambda m: shift(m.group(1))+m.group(2),t)
open(out,'w',encoding='utf-8').write(t)
print('entries',old_n,'->',n,'| block identical to input:',new==blk)
