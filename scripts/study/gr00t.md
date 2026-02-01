```sh
# Run the docker image in background

wsl mkdir -p ~/hf_cache

wsl docker run -it --gpus all -p 5555:5555 -v ~/hf_cache:/root/.cache/huggingface gr00t-dev:latest /bin/bash

# Run the docker image in foreground
cd gr00t
uv run python gr00t/eval/run_gr00t_server.py \
  --embodiment-tag UNITREE_G1 \
  --model-path nvidia/GR00T-N1.6-G1-PnPAppleToPlate \
  --host 0.0.0.0 --port 5555

wsl docker ps

pip3 uninstall torch torchvision torchaudio
pip3 install --pre torch torchvision torchaudio --index-url https://download.pytorch.org/whl/nightly/cu126
```