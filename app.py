from flask import Flask, render_template_string, request, send_file
import qrcode
import io

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>QR Code 產生器</title>
</head>
<body>
    <h1>QR Code 產生器</h1>

    <form method="POST">
        <label>輸入文字或網址：</label><br>
        <input type="text" name="text" style="width: 300px;" required>
        <button type="submit">產生</button>
    </form>

    {% if qr_generated %}
        <h2>你的 QR Code：</h2>
        <img src="/qrcode.png" alt="QR Code">
    {% endif %}

    <hr>
    <p>（這裡可以放廣告賺錢）</p>

</body>
</html>
"""

last_text = None

@app.route("/", methods=["GET", "POST"])
def index():
    global last_text
    if request.method == "POST":
        last_text = request.form.get("text")
    return render_template_string(HTML, qr_generated=(last_text is not None))

@app.route("/qrcode.png")
def qr_img():
    global last_text
    if not last_text:
        return "No QR code"
    img = qrcode.make(last_text)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")

if __name__ == "__main__":
    app.run()
