#!/bin/bash
# Diagnostic for the admin: why CUDA cannot start on the GPU the broker assigned. Run: gpurun -g 1 bash gpu_diag.sh
# Keeps the broker's CUDA_VISIBLE_DEVICES and reads settings only of the assigned GPU.
echo "$(date) broker CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
id
ls -l /dev/nvidia* 2>&1
cat /proc/driver/nvidia/version
for g in ${CUDA_VISIBLE_DEVICES//,/ }; do
  nvidia-smi -q -i "$g" | grep -iE -A3 "^ *(fabric|gpu recovery action|compute mode|driver model)"
done
systemctl is-active nvidia-fabricmanager nvidia-persistenced 2>&1
PY=$(cat <<'EOF'
import ctypes, time
lib = ctypes.CDLL("libcuda.so.1")
t = time.time(); rc = lib.cuInit(0)
name = ctypes.c_char_p(); lib.cuGetErrorName(rc, ctypes.byref(name))
n = ctypes.c_int(-1)
if rc == 0: lib.cuDeviceGetCount(ctypes.byref(n))
print(f"cuInit rc={rc} {name.value} count={n.value} after {time.time()-t:.1f}s")
EOF
)
python3 -c "$PY"
if command -v strace >/dev/null; then
  echo "--- failing system calls"
  timeout 200 strace -f -T -e trace=openat,ioctl python3 -c "$PY" 2>&1 | grep -E "nvidia|cuInit" | grep -E "= -1|cuInit|<[1-9][0-9]*\." | tail -20
fi
dmesg 2>&1 | grep -iE "xid|nvrm" | tail -8
echo "$(date) end"
