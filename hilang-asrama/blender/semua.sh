#!/bin/bash
# render semua plat: bash semua.sh PYTHON OUT_DIR [spp]
D=$(cd "$(dirname "$0")"; pwd)
for k in ampaian koridor bilikair; do "$1" $D/set_$k.py $2/$k --spp ${3:-32} && "$1" $D/lapis.py $2/$k $D/../assets/plat; done
