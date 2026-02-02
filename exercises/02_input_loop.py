# Bài tập 2: Input, vòng lặp
# Chạy: docker-compose run python-app python exercises/02_input_loop.py

# Vòng lặp for
for i in range(1, 6):
    print(f"Bước {i}")

# Dictionary
diem = {"Toán": 9, "Văn": 8, "Anh": 7}
for mon, diem_so in diem.items():
    print(f"  {mon}: {diem_so}")
