from flask import Flask, request, redirect, render_template_string
import sqlite3, os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "static/food"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ---------- DATABASE ----------
conn = sqlite3.connect("database.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS donations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    food TEXT,
    qty TEXT,
    time TEXT,
    location TEXT,
    image TEXT,
    status TEXT
)
""")
conn.close()

# ---------- STYLE + JS ----------
style = """
<style>
*{box-sizing:border-box;font-family:Poppins,Arial}
body{margin:0;background:linear-gradient(135deg,#667eea,#764ba2);min-height:100vh}
.nav{padding:15px 30px;color:white;font-size:24px;font-weight:600;background:rgba(0,0,0,0.15)}
.container{max-width:1100px;margin:40px auto}
.card{background:white;padding:20px;border-radius:15px;
box-shadow:0 15px 30px rgba(0,0,0,.2)}
input,button{width:100%;padding:12px;margin-top:10px;border-radius:8px;border:1px solid #ccc}
button{background:linear-gradient(135deg,#43cea2,#185a9d);color:white;
border:none;font-weight:600;cursor:pointer}
button:hover{transform:scale(1.03)}
img{width:100%;border-radius:10px;margin-top:10px;max-height:200px;object-fit:cover}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:20px}
.badge{padding:5px 12px;border-radius:20px;color:white;font-size:13px}
.Pending{background:#f1c40f}
.Approved{background:#2ecc71}
.Rejected{background:#e74c3c}
.red{background:linear-gradient(135deg,#ff416c,#ff4b2b)}
.btns{display:flex;gap:10px;margin-top:10px}
iframe{border-radius:10px;border:0;margin-top:10px}
</style>

<script>
function previewImage(input){
    let img=document.getElementById("preview");
    let reader=new FileReader();
    reader.onload=e=>{
        img.src=e.target.result;
        img.style.display="block";
    }
    reader.readAsDataURL(input.files[0]);
}
</script>
"""

# ---------- DONATE ----------
@app.route("/", methods=["GET","POST"])
def donate():
    if request.method=="POST":
        food=request.form["food"]
        qty=request.form["qty"]
        time=request.form["time"]
        location=request.form["location"]
        img=request.files["image"]

        filename=secure_filename(img.filename)
        img.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        conn=sqlite3.connect("database.db")
        conn.execute(
            "INSERT INTO donations(food,qty,time,location,image,status) VALUES(?,?,?,?,?,?)",
            (food,qty,time,location,filename,"Pending")
        )
        conn.commit(); conn.close()
        return redirect("/success")

    return render_template_string(style+"""
    <div class="nav">🍱 Food Donation Hub</div>
    <div class="card" style="max-width:420px;margin:50px auto">
        <h2>Donate Food</h2>
        <form method="post" enctype="multipart/form-data">
            <input name="food" placeholder="Food Name" required>
            <input name="qty" placeholder="Quantity (eg: 5 kg)" required>
            <input type="datetime-local" name="time" required>
            <input name="location" placeholder="Pickup Location" required>
            <input type="file" name="image" accept="image/*"
                   onchange="previewImage(this)" required>
            <img id="preview" style="display:none">
            <button>Submit Donation</button>
        </form>
    </div>
    """)

# ---------- SUCCESS ----------
@app.route("/success")
def success():
    return render_template_string(style+"""
    <div class="nav">🍱 Food Donation Hub</div>
    <div class="card" style="max-width:420px;margin:60px auto;text-align:center">
        <h2>🎉 Donation Submitted!</h2>
        <span class="badge Pending">Pending Approval</span>
        <p>Redirecting to Dashboard...</p>
        <meta http-equiv="refresh" content="3;url=/dashboard">
        <a href="/dashboard"><button>Go to Dashboard</button></a>
    </div>
    """)

# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    conn=sqlite3.connect("database.db")
    data=conn.execute("SELECT * FROM donations").fetchall()
    conn.close()

    cards=""
    for d in data:
        cards+=f"""
        <div class="card">
            <span class="badge {d[6]}">{d[6]}</span>
            <h3>{d[1]}</h3>
            <p>Quantity: {d[2]}</p>
            <p>Prepared Time: {d[3]}</p>
            <p><b>Location:</b> {d[4]}</p>
            <img src="/static/food/{d[5]}">
            <iframe height="180"
            src="https://www.google.com/maps?q={d[4]}&output=embed"></iframe>
        </div>
        """

    return render_template_string(style+"""
    <div class="nav">📊 Donor Dashboard</div>
    <div class="container">
        <div class="grid">"""+cards+"""</div>
        <br><center>
        <a href="/">+ Donate More</a> | <a href="/admin">Admin Panel</a>
        </center>
    </div>
    """)

# ---------- ADMIN ----------
@app.route("/admin")
def admin():
    conn=sqlite3.connect("database.db")
    data=conn.execute("SELECT * FROM donations").fetchall()
    conn.close()

    cards=""
    for d in data:
        cards+=f"""
        <div class="card">
            <h3>{d[1]}</h3>
            <span class="badge {d[6]}">{d[6]}</span>
            <p>{d[4]}</p>
            <img src="/static/food/{d[5]}">
            <div class="btns">
                <a href="/update/{d[0]}/Approved">
                    <button>Approve</button>
                </a>
                <a href="/update/{d[0]}/Rejected">
                    <button class="red">Reject</button>
                </a>
            </div>
        </div>
        """

    return render_template_string(style+"""
    <div class="nav">🔐 Admin Panel</div>
    <div class="container">
        <div class="grid">"""+cards+"""</div>
    </div>
    """)

# ---------- UPDATE ----------
@app.route("/update/<int:id>/<status>")
def update(id,status):
    conn=sqlite3.connect("database.db")
    conn.execute("UPDATE donations SET status=? WHERE id=?",(status,id))
    conn.commit(); conn.close()
    return redirect("/admin")

if __name__=="__main__":
    app.run(debug=True)