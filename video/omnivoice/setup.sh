set -x
pip install --break-system-packages -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu || pip install --break-system-packages -q torch torchaudio
pip install --break-system-packages -q omnivoice huggingface_hub
python3 -c "from huggingface_hub import snapshot_download as s;print(s('k2-fsa/OmniVoice',local_dir='/home/claude/ov/model'))"
echo SETUP_DONE
