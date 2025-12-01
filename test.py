import os
import json
import glob

# 1. Tìm file .nii.gz thật trong máy
search_path = "/kaggle/input/**/*"
found_files = glob.glob(f"{search_path}.nii.gz", recursive=True)

if not found_files:
    print("❌ LỖI: Không tìm thấy bất kỳ file .nii.gz nào trong /kaggle/input!")
    print("Bạn cần Add Data (thêm dữ liệu) vào Kaggle Notebook trước.")
else:
    real_image_path = found_files[0] # Lấy file đầu tiên tìm được
    print(f"✅ Đã tìm thấy file ảnh thật: {real_image_path}")

    # 2. Tạo nội dung JSON
    data = [
        {
            "image": real_image_path,
            "modal": "T2FLAIR"  # Giả định đây là ảnh T2FLAIR (bạn có thể sửa nếu biết chính xác)
        }
    ]

    # 3. Ghi đè vào file test_input.json cũ
    save_path = "/kaggle/working/test_input.json"
    with open(save_path, 'w') as f:
        json.dump(data, f, indent=4)
    
    print(f"✅ Đã cập nhật file {save_path} thành công!")