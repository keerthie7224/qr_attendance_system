# 🎓 QR Code Based Attendance System (Offline)

## 📘 Project Overview
This project is a **QR Code-based Attendance System** built using **Python, OpenCV, and Flask**.  
It automates the process of marking attendance using QR codes — each student has a unique QR code that can be scanned to log attendance in real time.

The system works **completely offline**, without any external APIs or internet connection.

---

## 🚀 Features
✅ Generate unique QR codes for each student  
✅ Scan QR codes via webcam using OpenCV  
✅ Automatically mark attendance with date and time  
✅ Prevent duplicate attendance for the same day  
✅ View attendance data in a Flask web dashboard  
✅ Works fully offline — perfect for college lab/demo environments  

---

## 🛠️ Technologies Used
| Component | Technology |
|------------|-------------|
| Programming Language | Python 3 |
| Backend | Flask |
| Frontend | HTML, CSS, Bootstrap |
| Libraries | OpenCV, qrcode, datetime, csv |
| Database | CSV file (can be upgraded to SQLite) |

---

## 📁 Folder Structure
qr_attendance_system/
│
├── app.py # Flask web dashboard
├── scan_qr.py # QR scanner using OpenCV
├── generate_qr.py # QR code generator
├── attendance.csv # Stores attendance records
│
├── static/
│ └── qr_codes/ # Folder containing student QR images
│
└── templates/
├── index.html # Home page
└── attendance.html # Attendance report page

---

## ⚙️ Installation & Setup

### 1️⃣ Prerequisites
Make sure you have Python installed (v3.8 or higher).  
Then install the required packages:
```bash
pip install flask qrcode opencv-python
2️⃣ Generate Student QR Codes

Edit the list of students in generate_qr.py:

students = [
    {"roll": "23B81A7224", "name": "Keerthi"},
    {"roll": "23B81A7225", "name": "Suhas"},
    {"roll": "23B81A7226", "name": "Divya"}
]
Run the generator:

python generate_qr.py


📂 This will create unique QR images for each student in static/qr_codes/.

🖼️ Example Screenshot:


QR codes generated for each student.

3️⃣ Run the QR Scanner

Execute the scanner to mark attendance:

python scan_qr.py


🧠 How it works:

The webcam opens.

You hold your student QR code in front of it.

Attendance gets marked in attendance.csv automatically.

💡 Note: Each student can only be marked once per day.

🖼️ Example Screenshot:


The webcam detects the QR code and logs the student’s attendance.

4️⃣ Run the Flask Web Dashboard

To view the attendance records:

python app.py


Now open your browser and go to:
👉 http://127.0.0.1:5000

🖼️ Home Page Screenshot:


Home page with link to Attendance Report.

Click “View Attendance Report” to see all records.

🖼️ Attendance Table Screenshot:


Attendance records displayed in a neat table.

🧠 How It Works

QR Generation: Each student’s roll number & name are encoded into a QR code.

QR Scanning: The webcam reads the QR and extracts student details.

Attendance Logging: The record is saved in a CSV file with date & time.

Flask Dashboard: Displays attendance in a browser in table format.

🧩 Example Output

Console Output (during scanning):

✅ Attendance marked for Keerthi (23B81A7224)
⚠️ Keerthi (23B81A7224) already marked today!


attendance.csv

23B81A7224,Keerthi,2025-11-12,15:42:31
23B81A7225,Suhas,2025-11-12,15:44:10

📊 Future Enhancements

🚀 Add admin login page (username/password)
📅 Filter attendance by date or student
📥 Export attendance to Excel or PDF
🧠 Integrate face recognition for hybrid attendance
💻 Upgrade database from CSV → SQLite/MySQL

🌟 Advantages

✅ Fast and error-free attendance process
✅ Prevents proxy attendance
✅ Reduces manual paperwork
✅ User-friendly web interface
✅ Fully offline ( no internet or API dependency)
✅ Easily extendable with database and authentication