cd /home/claude/film
one(){ last=$3; [ $3 = mons ] && last=m7; [ -s c/$1_$2_$last.wav ] && [ -s c/$1_$2_$last.mp4 ] || for i in 1 2; do timeout 1500 python3 scenes.py $1 $2 $3 >>$1.log 2>&1 && break; done; }
(for n in eyes loom door fight flee shield mons burn god; do one v el $n; done; for n in door fight flee shield; do one v en $n; done) &
(for n in map eyes loom door fight flee shield mons burn god inf xar city; do one h el $n; done; for n in map door fight flee shield xar; do one h en $n; done) &
wait; date >done.txt
