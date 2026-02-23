import os
from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_mysqldb import MySQL  # type: ignore[import-untyped]

app = Flask(__name__)

# Configure MySQL from environment variables
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER', 'default_user')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', 'default_password')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB', 'default_db')

# Initialize MySQL
mysql = MySQL(app)

def init_db():
    with app.app_context():
        cur = mysql.connection.cursor()
        cur.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INT AUTO_INCREMENT PRIMARY KEY,
            message TEXT
        );
        ''')
        mysql.connection.commit()
        cur.close()

@app.route('/health')
def health():
    """Health check endpoint for Docker/K8s and load balancers."""
    try:
        cur = mysql.connection.cursor()
        cur.execute('SELECT 1')
        cur.close()
        return jsonify({'status': 'healthy', 'database': 'connected'}), 200
    except Exception:
        return jsonify({'status': 'unhealthy', 'database': 'disconnected'}), 503

@app.route('/api/stats')
def stats():
    """Return message count and basic stats."""
    cur = mysql.connection.cursor()
    cur.execute('SELECT COUNT(*) FROM messages')
    count = cur.fetchone()[0]
    cur.close()
    return jsonify({'total_messages': count})

@app.route('/')
def hello():
    cur = mysql.connection.cursor()
    cur.execute('SELECT id, message FROM messages ORDER BY id DESC')
    messages = cur.fetchall()
    cur.close()
    return render_template('index.html', messages=messages)

@app.route('/submit', methods=['POST'])
def submit():
    new_message = request.form.get('new_message')
    cur = mysql.connection.cursor()
    cur.execute('INSERT INTO messages (message) VALUES (%s)', [new_message])
    mysql.connection.commit()
    new_id = cur.lastrowid
    cur.close()
    return jsonify({'message': new_message, 'id': new_id})

@app.route('/message/<int:msg_id>', methods=['DELETE'])
def delete_message(msg_id):
    """Delete a message by ID."""
    cur = mysql.connection.cursor()
    cur.execute('DELETE FROM messages WHERE id = %s', [msg_id])
    mysql.connection.commit()
    deleted = cur.rowcount
    cur.close()
    if deleted:
        return jsonify({'deleted': True, 'id': msg_id}), 200
    return jsonify({'deleted': False, 'id': msg_id}), 404

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)