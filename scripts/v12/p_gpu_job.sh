#!/bin/bash
# E5-P: decision-tree physics check, 10 votes per concept, two judges.  gpurun -g 1 bash scripts/v12/p_gpu_job.sh
# Needs r_normalised.jsonl from the round-3 job in $D. Runs only on an assigned GPU that starts CUDA and is free;
# otherwise exits at once, releasing the allocation.
M=/home/abhishek24024/flbds_data/models
D=/home/abhishek24024/flbds_data/v12
export PATH=/home/abhishek24024/flbds_env/bin:/usr/local/cuda/bin:$PATH CUDA_HOME=/usr/local/cuda
export VLLM_WORKER_MULTIPROC_METHOD=spawn
cd /home/abhishek24024/flbds_v12
echo "$(date) broker CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
PICK=""
for g in ${CUDA_VISIBLE_DEVICES//,/ }; do
  if CUDA_VISIBLE_DEVICES=$g python -c "import torch,sys;f,t=torch.cuda.mem_get_info();print(f'free {f/2**30:.1f} of {t/2**30:.1f} GiB');sys.exit(0 if f>0.9*t else 1)"; then
    PICK=$g; break
  fi
  echo "assigned GPU $g cannot start CUDA or is not free"
done
[ -z "$PICK" ] && { echo NO_WORKING_GPU; exit 1; }
export CUDA_VISIBLE_DEVICES=$PICK
echo "$(date) using assigned GPU $PICK"
set -x
python scripts/v12/r_gpu.py physics --model $M/gpt-oss-120b --data $D --votes 10 && echo STAGE_PHYSICS_OSS_OK
python scripts/v12/r_gpu.py physics --model $M/Qwen3-VL-32B-Instruct-FP8 --data $D --votes 10 && echo STAGE_PHYSICS_QWEN_OK
echo ALLDONE_P
