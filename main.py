#!/usr/bin/env python3
"""Script chính - chạy khi start container."""

def main():
    print("=" * 40)
    print("  Chào mừng đến với Python + Docker!")
    print("=" * 40)
    print()
    print("Một số lệnh hữu ích:")
    print("  docker-compose run python-app python main.py  # Chạy script này")
    print("  docker-compose run python-app python         # Mở Python REPL")
    print("  docker-compose run python-app python exercises/01_hello.py")
    print()
    print("Phiên bản Python:", __import__("sys").version.split()[0])
    print("=" * 40)


if __name__ == "__main__":
    main()
