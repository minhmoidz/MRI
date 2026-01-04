import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np
import os

# Đường dẫn thư mục kết quả
result_dir = "/kaggle/working/AutoRG-Brain/results"
output_png_dir = "/kaggle/working/AutoRG-Brain/visualizations"
os.makedirs(output_png_dir, exist_ok=True)

# Lấy danh sách file mask
files = [f for f in os.listdir(result_dir) if f.endswith(".nii.gz")]

print(f"🔍 Tìm thấy {len(files)} file kết quả. Đang xử lý...")

for f in files:
    file_path = os.path.join(result_dir, f)
    
    try:
        # Load file NIfTI
        img = nib.load(file_path)
        data = img.get_fdata()
        
        # Chọn lát cắt ở giữa (Slice index)
        slice_idx = data.shape[2] // 2 
        
        # Vẽ và lưu ảnh
        plt.figure(figsize=(6, 6))
        # Dùng cmap 'jet' cho màu sắc rực rỡ, hoặc 'gray' cho đen trắng
        plt.imshow(data[:, :, slice_idx], cmap='jet', alpha=0.8) 
        plt.title(f"File: {f}\n(Slice {slice_idx})")
        plt.axis('off')
        
        # Lưu ra file PNG
        save_name = f.replace(".nii.gz", ".png")
        save_path = os.path.join(output_png_dir, save_name)
        plt.savefig(save_path)
        plt.close()
        
        print(f"✅ Đã lưu ảnh: {save_path}")
        
    except Exception as e:
        print(f"❌ Lỗi khi đọc file {f}: {e}")

print(f"\n👉 Bạn hãy vào thư mục '{output_png_dir}' để xem ảnh kết quả nhé!")