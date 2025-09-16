import pandas as pd
import os

# Tentukan path ke file Excel dan folder file
excel_path = 'daftar_nama.xlsx' # Ganti dengan nama file Excel kamu
folder_path = 'D:\download\AIS_Sertif' # Ganti dengan path folder file kamu

try:
    # Baca data dari file Excel
    df = pd.read_excel(excel_path)

    # Iterasi setiap baris di DataFrame
    for index, row in df.iterrows():
        old_name = str(row['nama_lama']) # Pastikan nama kolom sesuai
        new_name = str(row['nama_baru']) # Pastikan nama kolom sesuai

        # Buat path lengkap untuk file lama dan file baru
        old_path = os.path.join(folder_path, old_name)
        new_path = os.path.join(folder_path, new_name)

        # Periksa apakah file lama ada sebelum diganti namanya
        if os.path.exists(old_path):
            try:
                os.rename(old_path, new_path)
                print(f"Berhasil mengganti nama '{old_name}' menjadi '{new_name}'.")
            except Exception as e:
                print(f"Gagal mengganti nama '{old_name}': {e}")
        else:
            print(f"File '{old_name}' tidak ditemukan. Melewatkan.")

except FileNotFoundError:
    print("Pastikan file Excel atau folder file yang kamu masukkan sudah benar.")
except KeyError:
    print("Pastikan nama kolom di file Excel kamu adalah 'nama_lama' dan 'nama_baru'.")
except Exception as e:
    print(f"Terjadi kesalahan: {e}")