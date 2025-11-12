import qrcode
import os

qr_folder = "static/qr_codes"
os.makedirs(qr_folder, exist_ok=True)

students = [
    {"roll": "23B81A7224", "name": "Keerthi"},
    {"roll": "23B81A7225", "name": "Suhas"},
    {"roll": "23B81A7226", "name": "Divya"}
]

for s in students:
    data = f"{s['roll']},{s['name']}"
    qr = qrcode.make(data)
    qr.save(os.path.join(qr_folder, f"{s['roll']}.png"))
    print(f"QR Code generated for {s['name']} ({s['roll']})")

print("✅ All QR codes generated successfully!")
