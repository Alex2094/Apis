import sys
from pathlib import Path

print("1. Importaciones basicas OK")

sys.path.insert(0, str(Path(__file__).parent))
print(f"2. Path: {Path(__file__).parent}")

try:
    from src.utils.config import Config
    print("3. Config importada OK")
except Exception as e:
    print(f"Error: {e}")
    input("Presiona Enter...")