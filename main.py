from flask import Flask, request, render_template
import random

app = Flask(__name__)

# 1. トップ
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけん入力フォーム
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# 3. じゃんけん結果
@app.route('/janken/play', methods=["POST"])
def janken_play():
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)
    cpu = random.choice(["rock", "scissor", "paper"])

    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu)


@app.route('/income/K25060/')
@app.route('/income/K25060/<visitor_id>')
def income_k25060(visitor_id=None):
    if visitor_id:
        message = f"{visitor_id}さんが来ています"
    else:
        message = "誰も来ていません"
    return f"<html><h1>K25060</h1><h2>{message}</h2></html>"


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
