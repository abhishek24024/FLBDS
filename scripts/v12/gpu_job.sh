#!/bin/bash
# V12 GPU job: E1 (species-recognition model + vision-language model) and E3/E4 with three language models.
# Normally started by scripts/v12/queue_job.sh, which retries until the broker gives a working GPU.
# By hand (server manual, sections 3.1 and 3.5):
#   tmux new -s v12 'cd ~/flbds_v12 && gpurun -g 1 bash scripts/v12/gpu_job.sh'
# The broker sets CUDA_VISIBLE_DEVICES. If it assigned more than one GPU, the job uses the first assigned GPU that can
# start CUDA (GPUs 2 and 3 on this host currently cannot). It never uses a GPU the broker did not assign.
M=/home/abhishek24024/flbds_data/models
D=/home/abhishek24024/flbds_data/v12
P=$D/photos_inat
mkdir -p $D
export PATH=/home/abhishek24024/flbds_env/bin:/usr/local/cuda/bin:$PATH CUDA_HOME=/usr/local/cuda
export PYTHONPATH=/home/abhishek24024/flbds_v12 VLLM_WORKER_MULTIPROC_METHOD=spawn
cd /home/abhishek24024/flbds_v12
echo "$(date) broker CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
PICK=""
for g in ${CUDA_VISIBLE_DEVICES//,/ }; do
  if CUDA_VISIBLE_DEVICES=$g python -c "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)" 2>/dev/null; then
    PICK=$g; break
  fi
  echo "assigned GPU $g cannot start CUDA"
done
if [ -z "$PICK" ]; then echo "NO_WORKING_GPU"; exit 1; fi  # release the allocation at once
export CUDA_VISIBLE_DEVICES=$PICK
echo "$(date) using GPU $PICK" | tee $D/cuda_ok
set -x
/home/abhishek24024/bioclip_env/bin/python scripts/v12/e1_bioclip.py $P $D $M/bioclip-2 && echo STAGE_E1_BIOCLIP_OK
python scripts/v12/run_e1_vlm.py --model $M/Qwen3-VL-32B-Instruct-FP8 --photos $P --bioclip $D/e1_bioclip.json --out $D && echo STAGE_E1_VLM_OK
python scripts/v12/run_e3_e4.py --model $M/Qwen3-VL-32B-Instruct-FP8 --out $D --seeds 3 && echo STAGE_E34_QWEN3VL_OK
python scripts/v12/run_e3_e4.py --model $M/Qwen2.5-72B-Instruct-FP8 --out $D --seeds 3 && echo STAGE_E34_QWEN25_72B_OK
python scripts/v12/run_e3_e4.py --model $M/Qwen2.5-7B-Instruct --out $D --seeds 3 && echo STAGE_E34_QWEN25_7B_OK
echo ALLDONE | tee $D/alldone
