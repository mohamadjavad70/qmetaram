from huggingface_hub import hf_hub_download

# شناسه مخزن و نام فایل مدل
repo_id = "TheBloke/Llama-3-3B-Instruct-GGUF"
filename = "Llama-3-3B-Instruct.Q4_K_M.gguf"

# مسیر مقصد دانلود (همان روت پروژه)
cache_dir = "/mnt/c/MotherNeuron"

if __name__ == "__main__":
    # این تابع فایل را دانلود و در پوشه‌ی مشخص‌شده ذخیره می‌کند
    path = hf_hub_download(
        repo_id=repo_id,
        filename=filename,
        cache_dir=cache_dir,
        token=True  # از توکن لاگین‌شده استفاده می‌کند
    )
    print(f"✅ Model downloaded to: {path}")
