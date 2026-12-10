#!/bin/sh
# driven v0+1: run one half-step at a time from step 5; stop after the first stage whose output has a negative node
for n in 5 6 7 8; do for p in A B; do
  python3 driven.py $n $p >> runon.log 2>&1 || { echo "FAILED $n$p" >> runon.log; exit 1; }
  k=$(grep -o "^NNEG = [0-9]*" st$n$p.out | cut -d' ' -f3)
  echo "STAGE $n$p NNEG=$k" >> runon.log
  [ "$k" != "0" ] && { echo "STOP first negative at $n$p" >> runon.log; exit 0; }
done; done
echo "STOP no negative through 8B" >> runon.log
