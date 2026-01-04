import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np
import os

# --- CẤU HÌNH ---
# Đường dẫn thư mục kết quả
result_dir = "/kaggle/working/AutoRG-Brain/results"

# Tìm file kết quả (mask) trong thư mục
files = os.listdir(result_dir)
seg_file = None
for f in files:
    if "_ana.nii.gz" in f or "_ab.nii.gz" in f:
        seg_file = os.path.join(result_dir, f)
        break

if seg_file:
    print(f"Đang hiển thị file: {seg_file}")
    
    # Load ảnh
    img = nib.load(seg_file)
    data = img.get_fdata()
    
    # Chọn một lát cắt ở giữa não để xem
    slice_idx = data.shape[2] // 2 
    
    plt.figure(figsize=(10, 10))
    
    # Hiển thị
    plt.imshow(data[:, :, slice_idx], cmap='gray')
    plt.title(f"Segmentation Mask (Slice {slice_idx})")
    plt.axis('off')
    plt.show()
else:
    print("Không tìm thấy file mask trong thư mục results. Bạn hãy kiểm tra lại!")