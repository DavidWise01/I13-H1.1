# REAL SEQUENCE -> H/P (v0+1). usage: bash real_to_hp.sh <one-letter amino-acid string>
# Each residue becomes H if its Kyte-Doolittle hydropathy is above zero (I V L F C M A), else P.
# One pass with tr: v0 used two seds and the second turned every H back into P, because histidine's letter is H.
# This throws away 18 of the 20 letters' differences: the point of the demo is to show what's lost.
echo "$1" | tr 'a-z' 'A-Z' | tr 'IVLFCMAGTSWYPHEQDNKR' 'HHHHHHHPPPPPPPPPPPPP'
