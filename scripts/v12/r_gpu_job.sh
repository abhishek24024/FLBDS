#!/bin/bash
# E5-R: both novelty pipelines.  gpurun -g 2 bash scripts/v12/r_gpu_job.sh
# The broker sets CUDA_VISIBLE_DEVICES. The job runs on the first ASSIGNED GPU that can start CUDA (GPU 1 currently
# cannot); it never uses a GPU the broker did not assign. If none works it exits at once, releasing the allocation.
M=/home/abhishek24024/flbds_data/models
D=/home/abhishek24024/flbds_data/v12
export PATH=/home/abhishek24024/flbds_env/bin:/usr/local/cuda/bin:$PATH CUDA_HOME=/usr/local/cuda
export VLLM_WORKER_MULTIPROC_METHOD=spawn
cd /home/abhishek24024/flbds_v12
echo "$(date) broker CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
PICK=""
for g in ${CUDA_VISIBLE_DEVICES//,/ }; do
  if CUDA_VISIBLE_DEVICES=$g python -c "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)" 2>/dev/null; then
    PICK=$g; break
  fi
  echo "assigned GPU $g cannot start CUDA"
done
[ -z "$PICK" ] && { echo NO_WORKING_GPU; exit 1; }
export CUDA_VISIBLE_DEVICES=$PICK
echo "$(date) using assigned GPU $PICK"
set -x
python scripts/v12/r_gpu.py rewrite --model $M/Qwen2.5-72B-Instruct-FP8 --data $D && echo STAGE_REWRITE_OK || exit 1
python scripts/v12/r_gpu.py judge --model $M/gpt-oss-120b --data $D && echo STAGE_JUDGE_OSS_OK
python scripts/v12/r_gpu.py tag --model $M/gpt-oss-120b --data $D && echo STAGE_TAG_OSS_OK
python scripts/v12/r_gpu.py judge --model $M/Qwen3-VL-32B-Instruct-FP8 --data $D && echo STAGE_JUDGE_QWEN_OK
echo ALLDONE_R
