import sys
import os

# Menambahkan folder proyek ke sys.path
# Ganti 'NAMA_FOLDER_PROYEK' dengan nama folder tempat Anda mengunggah file
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_root)

# Menghubungkan ke objek 'app' di dalam file app.py Anda
from app import app as application
