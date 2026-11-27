#!/bin/bash
# Resubmit the E5-R job every 30 min while no assigned GPU can start CUDA (at most 24 tries).
D=/home/abhishek24024/flbds_data/v12
rm -f $D/r_ended
for i in $(seq 1 24); do
  gpurun -g 1 bash /home/abhishek24024/flbds_v12/scripts/v12/r_gpu_job.sh > $D/job_r.log 2>&1
  if grep -q NO_WORKING_GPU $D/job_r.log; then
    echo "$(date) try $i: no working GPU ($(head -1 $D/job_r.log))" >> $D/r_retry.log
    mv $D/job_r.log $D/job_r_fail_$(date +%m%d_%H%M).log
    [ $i -lt 24 ] && sleep 1800
  else
    echo "$(date) try $i: ran" >> $D/r_retry.log; break
  fi
done
date > $D/r_ended
