from flask import Flask, request, render_template_string
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Net Lab</title>

<style>
* {
    box-sizing: border-box;
}

body {
    background: #101827;
    color: white;
    font-family: sans-serif;
    text-align: center;
    padding: 50px 15px;
}

.box {
    background: #1e293b;
    padding: 30px;
    border-radius: 18px;
    max-width: 380px;
    margin: auto;
    box-shadow: 0 10px 40px #0005;
}

h2 {
    color: #22c55e;
}

input, button {
    padding: 14px;
    margin: 12px 0;
    width: 100%;
    border-radius: 9px;
    border: none;
}

input {
    background: #334155;
    color: white;
}

button {
    background: #16a34a;
    color: white;
    font-size: 16px;
    cursor: pointer;
}

button:hover {
    background: #15803d;
}

.message {
    color: #4ade80;
}
</style>
</head>

<body>

<div class="box">

<h2>FREE NET LAB</h2>

<p>دریافت ۲۰ گیگ نت رایگان دولتی</p>

<form method="POST">

<input
name="test_id"
placeholder="شناسه "
maxlength="30"
required
>

<button type="submit">
دریافت اینترنت
</button>

</form>

<p class="message">{{ message }}</p>

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        test_id = request.form.get("test_id", "").strip()

        if not test_id or len(test_id) > 30:
            message = "شناسه معتبر نیست"

        else:
            now = datetime.now().strftime("%H:%M:%S")

            print("NEW LAB SUBMISSION")
            print("TEST ID:", test_id)
            print("TIME:", now)

            message = "درخواست اینترنت ارسال شد."

    return render_template_string(
        HTML,
        message=message
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
