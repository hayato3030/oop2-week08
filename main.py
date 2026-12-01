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

    # チェックされていれば "on"、未チェックなら None
    is_settai = bool(request.form.get("is_settai"))

    hand = request.form.get("hand", None)

    if is_settai:
        # 接待モード：後出しでもグーが出たことにして、CPUは必ず負ける
        if hand is None:
            hand = "rock"
        cpu = {"rock": "scissor", "scissor": "paper", "paper": "rock"}[hand]
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    is_win = False
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            is_win = (cpu == "scissor")
        elif hand == "scissor":
            is_win = (cpu == "paper")
        elif hand == "paper":
            is_win = (cpu == "rock")

        if hand is None:
            result_message = "後出しはダメです。"
        elif is_win:
            result_message = "{}の勝ち".format(name)
        else:
            result_message = "{}の負け".format(name)

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

@app.route('/income/K25060/')
@app.route('/income/K25060/<visitor_id>')
def income_k25060(visitor_id=None):
    if visitor_id:
        message = f"{visitor_id}さんが来ています"
    else:
        message = "誰も来ていません"
    return f"<html><h1>K25060</h1><h2>{message}</h2></html>"

# 4. 占い入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')
    
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
