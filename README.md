# Python cơ bản với Docker

Project setup nhỏ để học Python chạy trong Docker.

## Yêu cầu

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/) (thường đi kèm Docker Desktop)

## Cấu trúc

```
.
├── Dockerfile           # Định nghĩa image Python
├── docker-compose.yml   # Chạy service python-app
├── requirements.txt     # Thư viện Python (thêm dần)
├── main.py              # Script chạy mặc định
├── exercises/           # Bài tập mẫu
│   ├── 01_hello.py
│   └── 02_input_loop.py
└── README.md
```

## Cách dùng

### 1. Chạy script mặc định (main.py)

```bash
docker-compose run --rm python-app
```

Hoặc:

```bash
docker-compose run --rm python-app python main.py
```

### 2. Chạy file Python bất kỳ

```bash
docker-compose run --rm python-app python exercises/01_hello.py
docker-compose run --rm python-app python exercises/02_input_loop.py
```

### 3. Mở Python REPL (tương tác)

```bash
docker-compose run --rm python-app python
```

Trong REPL bạn có thể gõ: `print("Hello")`, `1 + 1`, v.v. Thoát bằng `exit()` hoặc Ctrl+D.

### 4. Build lại image (sau khi sửa Dockerfile hoặc requirements.txt)

```bash
docker-compose build
```

## Ghi chú

- Thư mục project được mount vào container (`.:/app`), nên sửa file `.py` trên máy là chạy được ngay, không cần build lại.
- Chỉ cần `docker-compose build` khi đổi `Dockerfile` hoặc `requirements.txt`.
- Dùng `--rm` để xóa container sau khi chạy xong, tránh rác.

Chúc bạn học Python vui!
