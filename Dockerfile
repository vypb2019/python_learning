# Python cơ bản - image nhẹ
FROM python:3.12-slim

# Thư mục làm việc trong container
WORKDIR /app

# Copy dependencies trước (tận dụng cache Docker)
COPY requirements.txt .

# Cài đặt thư viện (nếu có)
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ code vào container
COPY . .

# Mặc định chạy main.py khi start container
CMD ["python", "main.py"]
