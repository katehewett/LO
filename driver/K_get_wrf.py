#!/bin/bash

## forecast reservation
#SBATCH --reservation=forecast

## Walltime 
#SBATCH --time=02:00:00

## Do not return until the job is finished
#SBATCH --wait

CURRENT_USER=$(whoami)
source ~/.bashrc 
source /gscratch/macc/$CURRENT_USER/miniconda3/etc/profile.d/conda.sh
conda activate loenv

LOd=/gscratch/macc/$CURRENT_USER/LO/driver
: > "$LOd/wrf.log"

for i in 1 2 3; do
    echo "[$(date)] Run ${i} of 3..." >> "$LOd/wrf.log"
    python3 "$LOd/get_wrf.py" < /dev/null >> "$LOd/wrf.log" 2>&1
    
    if [ "$i" -lt 3 ]; then
        sleep 2400
    fi
done