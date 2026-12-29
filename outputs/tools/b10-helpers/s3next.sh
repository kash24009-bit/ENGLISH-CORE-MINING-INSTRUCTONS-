#!/bin/bash
# usage: s3next.sh <pid> <fid> <template>   (worksheet for an origin)
set -e; cd /home/claude; mkdir -p render/$1
python3 /home/user/english-core-mining-instructons-/outputs/tools/eng_s3_prep.py --pid $1 --fid $2 --template $3 --out render/$1/PREP.md 2>&1 | tail -2
