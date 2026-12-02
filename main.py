from flask import Flask, request, render_template
import random

app = Flask(__name__)


# 1. プロジェクトのトップページ
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんの入力画面
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# 3. じゃんけんの処理と結果表示
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # 名前を取得
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # 自分の手を取得
    hand = request.form.get("hand", None)

    # 接待モードを取得
    is_settai = bool(request.form.get("is_settai"))

    # 勝利判定の初期値
    is_win = False

    # 接待モードの場合
    if is_settai:

        # 手が未選択ならグーにする
        if hand is None:
            hand = "rock"

        # CPUは必ず負ける手を出す
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    else:
        # 通常モードはランダム
        cpu = random.choice(["rock", "scissor", "paper"])

    # じゃんけんの勝敗判定
    if hand == cpu:
        result_message = "あいこ"

    elif hand == "rock":
        if cpu == "scissor":
            result_message = "{}の勝ち".format(name)
            is_win = True
        else:
            result_message = "{}の負け".format(name)

    elif hand == "scissor":
        if cpu == "paper":
            result_message = "{}の勝ち".format(name)
            is_win = True
        else:
            result_message = "{}の負け".format(name)

    elif hand == "paper":
        if cpu == "rock":
            result_message = "{}の勝ち".format(name)
            is_win = True
        else:
            result_message = "{}の負け".format(name)

    else:
        result_message = "後出しはダメです。"

    # 結果画面を表示
    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)