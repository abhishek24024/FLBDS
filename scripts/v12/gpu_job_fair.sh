#!/bin/bash
# V12 GPU job, fair comparisons: E1 with the same candidate list; E3/E4 without the answer in the prompt.
#   tmux new -d -s v12fair 'gpurun -g 1 bash ~/flbds_v12/scripts/v12/gpu_job_fair.sh > ~/flbds_data/v12/job_fair.log 2>&1'
# Uses only the GPU the broker assigned (CUDA_VISIBLE_DEVICES is not changed).
M=/home/abhishek24024/flbds_data/models
D=/home/abhishek24024/flbds_data/v12
export PATH=/home/abhishek24024/flbds_env/bin:/usr/local/cuda/bin:$PATH CUDA_HOME=/usr/local/cuda
export PYTHONPATH=/home/abhishek24024/flbds_v12 VLLM_WORKER_MULTIPROC_METHOD=spawn
cd /home/abhishek24024/flbds_v12
python -c "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)" || { echo NO_WORKING_GPU; exit 1; }
set -x
python scripts/v12/run_e3_e4_blind.py --model $M/Qwen2.5-7B-Instruct --out $D/canary --seeds 2 --limit 2 || exit 1
echo STAGE_CANARY_OK
python scripts/v12/run_e3_e4_blind.py --model $M/Qwen2.5-7B-Instruct --out $D && echo STAGE_BLIND_7B_OK
python scripts/v12/run_e1_vlm_closed.py --model $M/Qwen3-VL-32B-Instruct-FP8 --photos $D/photos_inat --bioclip $D/e1_bioclip.json --out $D && echo STAGE_E1_CLOSED_OK
python scripts/v12/run_e3_e4_blind.py --model $M/Qwen3-VL-32B-Instruct-FP8 --out $D && echo STAGE_BLIND_32B_OK
python scripts/v12/run_e3_e4_blind.py --model $M/Qwen2.5-72B-Instruct-FP8 --out $D && echo STAGE_BLIND_72B_OK
echo ALLDONE_FAIR
