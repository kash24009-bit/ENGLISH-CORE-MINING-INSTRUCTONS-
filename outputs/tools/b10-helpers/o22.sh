#!/bin/bash
# usage: o22.sh <done pid> [<next pid> <next fid> <template>]   commit a 2022 origin, prepare the next worksheet
set -e; cd /home/claude
grep -A30 '^## qqueue' render/$1/NOTES-DRAFT.md | cut -c1-330
bash scripts/ucommit.sh $1 S3 "Y2022 S3 $1" Y2022
[ -n "$2" ] && bash scripts/s3next.sh $2 $3 $4
