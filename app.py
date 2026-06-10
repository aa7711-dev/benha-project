import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# دالة إنشاء قاعدة البيانات وحشوها بالبيانات الجاهزة
def init_db():
    conn = sqlite3.connect('university.db')
    cursor = conn.cursor()
    
    # إنشاء جدول الطلاب المطور ليشمل المواد الجديدة
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            seat_no TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            college TEXT NOT NULL,
            law_criminal_intro REAL,
            civil_sources REAL,
            law_criminal_general REAL,
            political_economy REAL,
            sharia_personal REAL,
            civil_provisions REAL,
            administrative_law REAL,
            public_international REAL,
            egyptian_law_history REAL,
            english_language REAL,
            total REAL,
            percentage REAL,
            result_status TEXT,
            grade TEXT
        )
    ''')
    
    # بيانات الطالبة "سلمى حسين" مجهزة بتقدير مقبول والمواد من 20
    # درجات المواد بالتسلسل: 12, 11, 13, 12, 14, 11, 13, 12, 11, 13 (المجموع 122 من 200)
    students_list = [
        ('25149', 'سلمى حسين محمود حسين', 'جامعة بنها - الفرقة الثانية - شعبة إنجليزي', 
         12.0, 11.0, 13.0, 12.0, 14.0, 11.0, 13.0, 12.0, 11.0, 13.0, 
         122.0, 61.0, 'ناجح', 'مقبول')
    ]
    
    cursor.executemany('''
        INSERT OR IGNORE INTO students (
            seat_no, name, college, 
            law_criminal_intro, civil_sources, law_criminal_general, political_economy, 
            sharia_personal, civil_provisions, administrative_law, public_international, 
            egyptian_law_history, english_language, 
            total, percentage, result_status, grade
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', students_list)
    
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('search.html')

@app.route('/search', methods=['POST'])
def search():
    seat_no = request.form.get('seat_no')
    
    if not seat_no:
        return redirect(url_for('home'))
        
    conn = sqlite3.connect('university.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM students WHERE seat_no = ?', (seat_no,))
    student = cursor.fetchone()
    conn.close()
    
    if student:
        return render_template('benha_result.html', student=student)
    else:
        return "عذراً، رقم الجلوس هذا غير مسجل في قاعدة البيانات للجامعة."

if __name__ == '__main__':
    app.run(debug=True)