import os
import shutil
from huggingface_hub import hf_hub_download

repo_id = "JiayuLei/AutoRG_Brain"
chk_dir = "checkpoints"  # Tải vào thư mục checkpoints cùng cấp

# Tạo thư mục nếu chưa có
os.makedirs(chk_dir, exist_ok=True)

files_to_download = [
    "AutoRG_Brain_SEG.model",
    "AutoRG_Brain_SEG.model.pkl",
    "RG_v1/AutoRG_Brain_RGv1.model",
    "RG_v1/AutoRG_Brain_RGv1.model.pkl",
    "RG_v2/AutoRG_Brain_RGv2.model", 
    "RG_v2/AutoRG_Brain_RGv2.model.pkl"
]

print("🚀 Bắt đầu tải Model Weights từ HuggingFace...")

for filename in files_to_download:
    try:
        print(f"⬇️  Downloading {filename}...")
        downloaded_path = hf_hub_download(
            repo_id=repo_id, filename=filename, local_dir=chk_dir, local_dir_use_symlinks=False
        )
        
        # Logic di chuyển file từ thư mục con ra ngoài (Flatten)
        file_name_only = os.path.basename(filename)
        dest_path = os.path.join(chk_dir, file_name_only)
        
        if downloaded_path != dest_path:
            shutil.move(downloaded_path, dest_path)
            print(f"   📦 Đã chuyển ra: {file_name_only}")
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")

# Dọn dẹp thư mục rỗng
for sub in ["RG_v1", "RG_v2"]:
    p = os.path.join(chk_dir, sub)
    if os.path.exists(p): shutil.rmtree(p)

print("✅ Hoàn tất! Model đã sẵn sàng trong thư mục checkpoints/")
