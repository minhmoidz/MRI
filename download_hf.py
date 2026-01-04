import os

# Đường dẫn gốc của dự án
project_root = "/kaggle/working/AutoRG-Brain"

# 1. Tạo file requirements.txt (Lưu phiên bản thư viện chuẩn)
req_content = """transformers==4.26.1
nibabel
huggingface_hub
matplotlib
torch
"""
with open(os.path.join(project_root, "requirements.txt"), "w") as f:
    f.write(req_content)

# 2. Tạo file .gitignore (Chặn file nặng không cho lên Git)
gitignore_content = """# Ignore Model Weights (Heavy files)
checkpoints/
*.model
*.model.pkl
*.pth
*.nii.gz

# Ignore Data & Results
data/
results/
visualizations/
temp/
raw_data/

# Ignore System/Cache files
__pycache__/
*.pyc
.ipynb_checkpoints/
.DS_Store
.git/
"""
with open(os.path.join(project_root, ".gitignore"), "w") as f:
    f.write(gitignore_content)

# 3. Tạo script tải model tự động (download_weights.py)
# Script này chứa logic xử lý folder con RG_v1 mà ta đã fix
download_script = """import os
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
"""
with open(os.path.join(project_root, "download_weights.py"), "w") as f:
    f.write(download_script)

# 4. Tạo script cài đặt môi trường (setup.sh)
setup_script = """#!/bin/bash
echo "🔧 BẮT ĐẦU CÀI ĐẶT MÔI TRƯỜNG AUTORG-BRAIN..."

# Tạo các thư mục cần thiết
mkdir -p checkpoints data results visualizations

# Cài thư viện
echo "📦 Đang cài pip requirements..."
pip install -r requirements.txt

# Tải weights
echo "⬇️  Đang chạy script tải Model..."
python3 download_weights.py

echo "🎉 Cài đặt xong! Bạn có thể bắt đầu chạy test."
"""
with open(os.path.join(project_root, "setup.sh"), "w") as f:
    f.write(setup_script)

# 5. Tạo script xem ảnh (visualize.py)
viz_script = """import nibabel as nib
import matplotlib.pyplot as plt
import os

result_dir = "results"
output_dir = "visualizations"
os.makedirs(output_dir, exist_ok=True)

files = [f for f in os.listdir(result_dir) if f.endswith(".nii.gz")]
print(f"🔍 Tìm thấy {len(files)} file kết quả.")

for f in files:
    try:
        img = nib.load(os.path.join(result_dir, f))
        data = img.get_fdata()
        slice_idx = data.shape[2] // 2
        
        plt.figure(figsize=(6, 6))
        plt.imshow(data[:, :, slice_idx], cmap='jet', alpha=0.8)
        plt.title(f"{f} (Slice {slice_idx})")
        plt.axis('off')
        
        save_path = os.path.join(output_dir, f.replace(".nii.gz", ".png"))
        plt.savefig(save_path)
        plt.close()
        print(f"✅ Đã lưu ảnh: {save_path}")
    except Exception as e:
        print(f"❌ Lỗi {f}: {e}")
"""
with open(os.path.join(project_root, "visualize.py"), "w") as f:
    f.write(viz_script)

print("✅ Đã tạo toàn bộ file cấu hình (setup.sh, requirements.txt, .gitignore...) thành công!")