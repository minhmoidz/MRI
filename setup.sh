#!/bin/bash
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
