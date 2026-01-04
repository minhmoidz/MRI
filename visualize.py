import nibabel as nib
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
