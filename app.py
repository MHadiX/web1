
from flask import Flask, request, make_response, redirect

app = Flask(__name__)

FLAG = "XSec{c00k13s_c4n_b3_f4k3d}"

STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono&display=swap');

* { margin:0; padding:0; box-sizing:border-box; }

body {
    background:#080808;
    color:#eee;
    font-family:Inter,sans-serif;
    min-height:100vh;
    display:flex;
    align-items:center;
    justify-content:center;
    padding:24px;
}

.container { width:100%; max-width:760px; }

.navbar {
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:45px;
}

.logo { font-size:23px; font-weight:800; }
.logo span { color:#ed1c24; }

.tag {
    color:#888;
    font-size:10px;
    letter-spacing:2px;
    border:1px solid #292929;
    padding:9px 12px;
}

.card {
    background:#101010;
    border:1px solid #252525;
    border-top:3px solid #ed1c24;
    padding:45px;
    border-radius:6px;
}

.status {
    display:inline-block;
    background:#211112;
    color:#ff555b;
    border:1px solid #512023;
    padding:7px 12px;
    font-size:10px;
    letter-spacing:1px;
    margin-bottom:24px;
}

h1 {
    font-size:clamp(29px,5vw,42px);
    letter-spacing:-1.5px;
    margin-bottom:14px;
}

p { color:#999; font-size:14px; line-height:1.8; }

.divider {
    height:1px;
    background:#292929;
    margin:28px 0;
}

.info {
    display:flex;
    justify-content:space-between;
    margin:15px 0;
    font-size:12px;
    color:#888;
}

.info strong { color:#ddd; }

button {
    width:100%;
    background:#ed1c24;
    border:none;
    color:white;
    padding:15px;
    font-size:13px;
    font-weight:700;
    cursor:pointer;
    margin-top:25px;
    border-radius:3px;
    transition:.2s;
}

button:hover { background:#c9141b; }

.flag {
    background:#090909;
    border:1px solid #333;
    padding:19px;
    margin-top:25px;
    font-family:'JetBrains Mono',monospace;
    color:#ff555b;
    overflow-wrap:anywhere;
}

.footer {
    text-align:center;
    color:#555;
    font-size:10px;
    margin-top:25px;
    letter-spacing:1px;
}

.footer span { color:#ed1c24; }

@media(max-width:500px) {
    .card { padding:27px 22px; }
}
</style>
"""

def page(content):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>XSec Solutions | Security Portal</title>
        {STYLE}
    </head>
    <body>
        <div class="container">
            <div class="navbar">
                <div class="logo"><span>X</span>Sec Solutions</div>
                <div class="tag">SECURITY PORTAL</div>
            </div>

            <div class="card">
                {content}
            </div>

            <div class="footer">
                LEARN. BUILD. COMPETE. GROW. ·
                <span>XSEC SOLUTIONS</span>
            </div>
        </div>
    </body>
    </html>
    """

@app.route("/", methods=["GET", "POST"])
def index():

    role = request.cookies.get("role")

    # First visit: show login page
    if role is None:
        content = """
        <div class="status">● AUTHENTICATION REQUIRED</div>
        <h1>Welcome to <span style="color:#ed1c24">XSec Solutions.</span></h1>
        <p>Access the XSec Security Portal. Sign in to continue to your dashboard.</p>

        <div class="divider"></div>

        <div class="info">
            <span>ACCESS TYPE</span>
            <strong>GUEST ACCOUNT</strong>
        </div>

        <form method="POST">
            <button type="submit">LOGIN AS GUEST →</button>
        </form>
        """
        return page(content)

    # Guest dashboard
    if role == "guest":
        content = """
        <div class="status">● GUEST SESSION ACTIVE</div>
        <h1>Welcome back, <span style="color:#ed1c24">Guest.</span></h1>
        <p>You have successfully entered the XSec Solutions portal.
        Some resources are restricted to administrators.</p>

        <div class="divider"></div>

        <div class="info">
            <span>YOUR ACCESS LEVEL</span>
            <strong>GUEST</strong>
        </div>

        <div class="info">
            <span>ADMIN RESOURCES</span>
            <strong style="color:#ed1c24">RESTRICTED</strong>
        </div>
        """
        return page(content)

    # Admin dashboard
    if role == "admin":
        content = f"""
        <div class="status">● ADMIN ACCESS GRANTED</div>
        <h1>Welcome back, <span style="color:#ed1c24">Admin.</span></h1>
        <p>Administrator privileges successfully detected.
        You have accessed the restricted resources.</p>

        <div class="divider"></div>

        <div class="info">
            <span>ACCESS LEVEL</span>
            <strong>ADMINISTRATOR</strong>
        </div>

        <div class="flag">{FLAG}</div>
        """
        return page(content)

    return page("<h1>Invalid session</h1><p>Please restart your session.</p>")

@app.after_request
def set_guest_cookie(response):
    if request.method == "POST" and response.status_code == 200:
        response.set_cookie("role", "guest")
    return response
