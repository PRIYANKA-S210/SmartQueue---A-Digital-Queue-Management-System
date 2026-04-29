from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

queue = []
current_user = None
token_number = 1   # ✅ NEW (for token system)

ADMIN_USER = "admin"
ADMIN_PASS = "1234"

# HOME (User Check-in)
@app.route('/', methods=['GET', 'POST'])
def home():
    global token_number

    if request.method == 'POST':
        name = request.form['name'].strip()

        if name:
            token = f"A-{token_number}"   # ✅ TOKEN FORMAT
            queue.append(f"{name} ({token})")
            token_number += 1

            return render_template(
                'index.html',
                queue=queue,
                current_user=current_user,
                message=f"✅ Token {token} generated!"
            )

    return render_template(
        'index.html',
        queue=queue,
        current_user=current_user
    )

# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == ADMIN_USER and request.form['password'] == ADMIN_PASS:
            session['admin'] = True
            return redirect('/admin')
        return render_template('login.html', error="Invalid credentials")

    return render_template('login.html')

# LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ADMIN PANEL
@app.route('/admin')
def admin():
    if not session.get('admin'):
        return redirect('/login')

    return render_template('admin.html', current_user=current_user, queue=queue)

# NEXT TOKEN (ADMIN ONLY)
@app.route('/next')
def next_token():
    global current_user

    if not session.get('admin'):
        return redirect('/login')

    if queue:
        current_user = queue.pop(0)

    return redirect('/admin')

# ✅ PUBLIC DASHBOARD
@app.route('/dashboard')
def dashboard():
    return render_template(
        'dashboard.html',
        queue=queue,
        current_user=current_user
    )

if __name__ == '__main__':
    app.run(debug=True)