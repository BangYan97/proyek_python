import json
import subprocess

username = input("Masukkan username GitHub: ").strip() or "BangYan97"
url = f"https://api.github.com/users/{username}"

hasil = subprocess.run(["curl", "-s", url], capture_output=True, text=True)
data = json.loads(hasil.stdout)

if "message" in data and data["message"] == "Not Found":
    print("Username tidak ditemukan.")
else:
    print("\n--- Info Profil GitHub ---")
    print("Username    :", data.get("login"))
    print("Nama        :", data.get("name") or "(Belum diisi)")
    print("Repo Publik :", data.get("public_repos"))
    print("Followers   :", data.get("followers"))
    print("Following   :", data.get("following"))

