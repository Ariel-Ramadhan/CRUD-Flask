from flask import Flask, render_template, request, redirect, url_for, flash
from flaskext.mysql import MySQL
import pymysql

app = Flask(__name__)
app.secret_key = "IhT7PQhwhE-UeJKFO9vg4WVQ18v-FlKwUkSRasKmS8U"

mysql = MySQL()

# Konfigurasi MySQL database
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = ''   
app.config['MYSQL_DATABASE_DB'] = 'testingdb'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'

mysql.init_app(app)

@app.route('/')
def Index():
    conn = mysql.connect()
    cur = conn.cursor(pymysql.cursors.DictCursor)
    cur.execute('SELECT * FROM employee')
    data = cur.fetchall()
    cur.close()
    return render_template('index.html', employee=data)

@app.route('/add_employee', methods=['POST'])
def add_employee():
    conn = mysql.connect()
    cur = conn.cursor(pymysql.cursors.DictCursor)
    if request.method == 'POST':
        fullname = request.form['fullname']
        phone = request.form['phone']
        email = request.form['email']
        cur.execute("INSERT INTO employee (name, email, phone) VALUES (%s, %s, %s)",
                    (fullname, email, phone))
        conn.commit()
        flash('Employee added successfully')
    return redirect(url_for('Index'))

@app.route('/edit/<int:id>', methods=['GET'])
def get_employee(id):
    conn = mysql.connect()
    cur = conn.cursor(pymysql.cursors.DictCursor)
    cur.execute('SELECT * FROM employee WHERE id = %s', (id,))
    data = cur.fetchone()
    cur.close()
    return render_template('edit.html', employee=data)

@app.route('/update/<int:id>', methods=['POST'])
def update_employee(id):
    if request.method == 'POST':
        fullname = request.form['fullname']
        phone = request.form['phone']
        email = request.form['email']
        conn = mysql.connect()
        cur = conn.cursor(pymysql.cursors.DictCursor)
        cur.execute("""
            UPDATE employee
            SET name = %s, email = %s, phone = %s
            WHERE id = %s
        """, (fullname, email, phone, id))
        conn.commit()
        flash('Employee updated successfully')
    return redirect(url_for('Index'))

@app.route('/delete/<int:id>', methods=['GET', 'POST'])
def delete_employee(id):
    conn = mysql.connect()
    cur = conn.cursor(pymysql.cursors.DictCursor)
    cur.execute('DELETE FROM employee WHERE id = %s', (id,))
    conn.commit()
    flash('Employee removed successfully')
    return redirect(url_for('Index'))

if __name__ == "__main__":
    app.run(port=3000, debug=True)
