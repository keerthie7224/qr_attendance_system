from flask import Flask, render_template
import csv

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/attendance')
def attendance():
    records = []
    with open('attendance.csv', 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            records.append(row)
    return render_template('attendance.html', records=records)

if __name__ == '__main__':
    app.run(debug=True)
