import sys

from rich import print

def main():
    print("Hallo, saya sedang belajar Python!")
    print(f"Versi Python : {sys.version_info.major}.{sys.version_info.minor}")
    print(f"Interpreter : {sys.executable}")
    print(f"Di dalam venv: {sys.prefix != sys.base_prefix}")
    print("[bold green]Berhasil![/bold green]")

if __name__ == "__main__":
    main()