import cv2
import datetime
import csv
import os

# Prevent duplicate attendance
def already_marked(roll, date):
    if not os.path.exists('attendance.csv'):
        return False
    with open('attendance.csv', 'r') as f:
        for line in f:
            data = line.strip().split(',')
            if len(data) >= 3 and data[0] == roll and data[2] == date:
                return True
    return False

def mark_attendance(roll, name):
    now = datetime.datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")
    if not already_marked(roll, date):
        with open('attendance.csv', 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([roll, name, date, time])
        print(f"✅ Attendance marked for {name} ({roll})")
    else:
        print(f"⚠️ {name} ({roll}) already marked today!")

cap = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

print("🎥 QR Scanner Started — Press 'q' to quit")

while True:
    success, frame = cap.read()
    data, bbox, _ = detector.detectAndDecode(frame)
    if data:
        try:
            roll, name = data.split(',')
            mark_attendance(roll.strip(), name.strip())
            cv2.putText(frame, f"Marked: {name}", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        except ValueError:
            cv2.putText(frame, "Invalid QR Format", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("QR Attendance Scanner", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
