from flask import Flask, request, render_template
from datetime import datetime
import random

app = Flask(__name__)

# 占い結果のメッセージ（5段階）
URANAI_MESSAGES = {
    5: "最高の一日になります！何事もうまくいくでしょう。",
    4: "良いことがありそうです。積極的に行動しましょう。",
    3: "平穏な一日です。いつも通りのペースを大切に。",
    2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
    1: "今日は無理をせず、ゆっくり休むのが吉です。",
}
URANAI_ERROR_MESSAGE = "入力不備で占えませんでした"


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


# 4. 占い入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


def calc_uranai(name, birthday_str, today_int=None):
    """占い結果(1〜5)とメッセージを返す。入力不備のときは1とエラーメッセージ。"""
    name = (name or "").strip()
    birthday_str = (birthday_str or "").strip()
    if not name or not birthday_str:
        return 1, URANAI_ERROR_MESSAGE

    try:
        birth_int = int(datetime.strptime(birthday_str, "%Y-%m-%d").strftime("%Y%m%d"))
    except ValueError:
        return 1, URANAI_ERROR_MESSAGE

    if today_int is None:
        today_int = int(datetime.now().strftime("%Y%m%d"))

    results_table = [5, 1, 3, 2, 4]
    diff = abs(today_int - birth_int)
    index = (diff * len(name)) % 5
    rank = results_table[index]
    return rank, URANAI_MESSAGES[rank]


# 5. 占い結果
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "")
    rank, message = calc_uranai(name, birthday)
    return render_template('uranai_play.html',
                           name=name,
                           birthday=birthday,
                           rank=rank,
                           message=message,
                           is_error=(message == URANAI_ERROR_MESSAGE))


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
