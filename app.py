from flask import Flask, render_template

app = Flask(__name__)

# بيانات المحاضرات
LECTURES = [
    {"id": 1, "number": "الأولى", "doctor": "مصطفى الحاج", "title": "Introduction to radiology", "link": "https://t.me/september216thbatchradio/5", "icon": "radiation", "color": "blue"},
    {"id": 2, "number": "الثانية", "doctor": "سيف الظفري", "title": "Neuroimaging", "link": "https://t.me/september216thbatchradio/16", "extra": [{"t": "🍂 حل الأسئلة", "l": "https://t.me/september216thbatchradio/17"}], "icon": "brain", "color": "purple"},
    {"id": 3, "number": "الثالثة", "doctor": "آمال بافقية", "title": "Chest imaging", "link": "https://t.me/september216thbatchradio/20", "icon": "wind", "color": "cyan"},
    {"id": 4, "number": "الرابعة", "doctor": "سبأ عامر", "title": "Abdominal imaging", "link": "https://t.me/september216thbatchradio/29", "icon": "activity", "color": "emerald"},
    {"id": 5, "number": "الخامسة", "doctor": "إيناس الحاشدي", "title": "Breast imaging / Head & Neck", "link": "https://t.me/september216thbatchradio/30", "extra": [{"t": "Head and Neck imaging", "l": "https://t.me/september216thbatchradio/38"}], "icon": "layers", "color": "pink"},
    {"id": 6, "number": "السادسة", "doctor": "عبير الشرجي", "title": "CVS imaging", "link": "https://t.me/september216thbatchradio/40", "icon": "heart-pulse", "color": "red"},
    {"id": 7, "number": "السابعة", "doctor": "وفاء مرشد", "title": "Obstetrics & Gynecology", "link": "https://t.me/september216thbatchradio/42", "icon": "baby", "color": "rose"},
    {"id": 8, "number": "الثامنة", "doctor": "محمود الحداد", "title": "Genitourinary imaging", "link": "https://t.me/september216thbatchradio/49", "icon": "stethoscope", "color": "indigo"},
    {"id": 9, "number": "التاسعة", "doctor": "منير الشكري", "title": "Joint and Bone imaging", "link": "https://t.me/september216thbatchradio/53?single", "icon": "bone", "color": "orange"},
    {"id": 10, "number": "العاشرة", "doctor": "عبدالقادر الفلاحي", "title": "Interventional radiology", "link": "https://t.me/september216thbatchradio/80", "icon": "syringe", "color": "amber"},
    {"id": 11, "number": "الحادية عشرة", "doctor": "أسامة العواضي", "title": "Musculoskeletal imaging", "link": "https://t.me/september216thbatchradio/61", "icon": "dna", "color": "teal"},
    {"id": 12, "number": "الثانية عشر", "doctor": "محمد ذاوود", "title": "Pediatric Radiology", "link": "https://t.me/september216thbatchradio/86", "icon": "user", "color": "yellow"},
    {"id": 13, "number": "الثالثة عشر", "doctor": "بشرى الشرعي", "title": "Revision", "link": "https://t.me/september216thbatchradio/96", "icon": "refresh-cw", "color": "gray"},
]

@app.route('/')
def index():
    return render_template('index.html', lectures=LECTURES)

if __name__ == '__main__':
    app.run(debug=True, port=3000)