# Sử dụng Python image nhẹ
FROM python:3.9-slim-buster

# Thiết lập thư mục làm việc
WORKDIR /app

# Copy file requirements trước để tận dụng cache của Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ code vào
COPY . .

# Mở port 80
EXPOSE 80

# Chạy app
CMD ["python", "app.py"]