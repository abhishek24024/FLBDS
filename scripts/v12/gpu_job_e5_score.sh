#!/bin/bash
# E5 scoring: two judges from different model families score the concepts and the known-solution control set.
#   gpurun -g 1 bash scripts/v12/gpu_job_e5_score.sh
M=/home/abhishek24024/flbds_data/models
D=/home/abhishek24024/flbds_data/v12
export PATH=/home/abhishek24024/flbds_env/bin:/usr/local/cuda/bin:$PATH CUDA_HOME=/usr/local/cuda
export VLLM_WORKER_MULTIPROC_METHOD=spawn
cd /home/abhishek24024/flbds_v12
python -c "import torch,sys;sys.exit(0 if torch.cuda.is_available() else 1)" || { echo NO_WORKING_GPU; exit 1; }
set -x
for S in controls concepts; do
  python scripts/v12/e5_hybrid.py --model $M/bge-large-en-v1.5 --pool $D/e5_prior_art_pool.json --in $D/e5_${S}_retrieved.jsonl --out $D/e5_${S}_with_prior_art.jsonl && echo STAGE_HYBRID_${S}_OK || exit 1
done
for J in phi-4 Qwen3-VL-32B-Instruct-FP8; do
  for S in controls concepts; do
    python scripts/v12/e5_score.py --model $M/$J --concepts $D/e5_${S}_with_prior_art.jsonl --out $D/e5_scores_${S}_$J.jsonl && echo STAGE_${J}_${S}_OK
  done
done
echo ALLDONE_E5
