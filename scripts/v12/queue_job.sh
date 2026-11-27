#!/bin/bash
# Keep the V12 GPU job queued until it gets a working GPU. Run inside tmux on the server:
#   tmux new -d -s v12q 'bash ~/flbds_v12/scripts/v12/queue_job.sh'
#
# Why a loop and not a single gpurun: the broker counts GPU 2 as idle although it cannot start CUDA (it needs an
# admin reset), so a single request is handed GPU 2 at once and fails instead of waiting in the queue.
#
# Rules (to spend little budget and never hold a working GPU we don't use):
#   * check `gpurun --status` every 2 minutes (free);
#   * request a GPU only when the GPU map changed since the last failed try, or every 2 hours (in case of a reset);
#   * ask for 1 GPU; if that fails and exactly one of GPUs 0/1 is idle, ask for 2, so the pair must contain a
#     broken GPU and the job runs on the working one;
#   * if there is no idle GPU, gpurun waits in the broker's real queue;
#   * a failed try ends in about 30 s; stop after 48 hours or once the job has started.
D=/home/abhishek24024/flbds_data/v12
JOB=/home/abhishek24024/flbds_v12/scripts/v12/gpu_job.sh
LOG=$D/queue.log
mkdir -p $D
rm -f $D/cuda_ok $D/alldone
log() { echo "$(date '+%F %T') $*" | tee -a $LOG; }
map() { gpurun --status | grep -E '^[0-3] ' | awk '{print $1, $2, $3}' | tr '\n' ';'; }
try() {
  log "requesting $1 GPU(s); map: $(map)"
  gpurun -g "$1" bash $JOB >> $D/job.log 2>&1
  [ -f $D/cuda_ok ]
}
START=$(date +%s); LAST_MAP=""; LAST_TRY=0
log "queue started"
while [ $(( $(date +%s) - START )) -lt $((48 * 3600)) ]; do
  M=$(map); NOW=$(date +%s)
  if [ "$M" != "$LAST_MAP" ] || [ $((NOW - LAST_TRY)) -ge 7200 ]; then
    LAST_TRY=$NOW
    if try 1; then log "job ran on a working GPU; see job.log"; exit 0; fi
    M=$(map)
    IDLE01=$(echo "$M" | tr ';' '\n' | grep -cE '^[01] idle')
    if [ "$IDLE01" -eq 1 ]; then
      if try 2; then log "job ran on a working GPU (2-GPU request); see job.log"; exit 0; fi
    fi
    log "no working GPU this time"
    LAST_MAP=$(map)
  fi
  sleep 120
done
log "gave up after 48 hours"
