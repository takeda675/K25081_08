
from flask import Flask, render_template, request
from datetime import datetime
import random

app = Flask(__name__)


# ==============================
# 1. プロジェクトのトップページ
# ==============================
@app.route("/")
def index():
    return render_template("index.html")


# ==============================
# 2. じゃんけんの入力画面
# ==============================
@app.route("/janken")
def janken():
    return render_template("janken_form.html")


# ==============================
# 3. じゃんけんの処理と結果表示
# ==============================
@app.route("/janken/play", methods=["POST"])
def janken_play():

    # 名前を取得
    name = request.form.get("name", "").strip()

    if not name:
        name = "名無しさん"

    # 手を取得
    hand = request.form.get("hand")

    # 手の対応表
    hands = {
        "rock": "グー",
        "scissor": "チョキ",
        "paper": "パー"
    }

    # 接待モードを取得
    is_settai = bool(request.form.get("is_settai"))

    # 勝利判定の初期値
    is_win = False

    # 手が未選択の場合
    if hand not in hands:
        cpu = random.choice(list(hands.keys()))
        result_message = "手を選択してください"

    else:

        # 接待モードの場合
        if is_settai:

            # CPUは必ず負ける手を出す
            if hand == "rock":
                cpu = "scissor"
            elif hand == "scissor":
                cpu = "paper"
            else:
                cpu = "rock"

        else:
            # 通常モードはランダム
            cpu = random.choice(list(hands.keys()))

        # じゃんけんの勝敗判定
        if hand == cpu:
            result_message = "あいこです！"

        elif (
            (hand == "rock" and cpu == "scissor")
            or (hand == "scissor" and cpu == "paper")
            or (hand == "paper" and cpu == "rock")
        ):
            result_message = f"{name}さんの勝ちです！"
            is_win = True

        else:
            result_message = f"{name}さんの負けです！"

    # 結果画面を表示
    return render_template(
        "janken_play.html",
        name=name,
        hand=hands.get(hand, ""),
        cpu=hands.get(cpu, ""),
        result_message=result_message,
        is_win=is_win
    )


# ==============================
# 4. 占いアプリ：入力画面
# ==============================
@app.route("/uranai")
def uranai():
    return render_template("uranai_form.html")


# ==============================
# 5. 占いアプリ：結果画面
# ==============================
@app.route("/uranai/play", methods=["POST"])
def uranai_play():

    # 入力情報を取得
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "").strip()

    # 占い結果の対応表
    results_table = [5, 1, 3, 2, 4]

    # 5段階のメッセージ
    messages = {
        5: "最高の一日になります！何事もうまくいくでしょう。",
        4: "良いことがありそうです。積極的に行動しましょう。",
        3: "平穏な一日です。いつも通りのペースを大切に。",
        2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
        1: "今日は無理をせず、ゆっくり休むのが吉です。"
    }

    try:

        # 名前・生年月日の入力チェック
        if not name or not birthday_str:
            raise ValueError

        # 生年月日を日付に変換
        birth_date = datetime.strptime(
            birthday_str, "%Y-%m-%d"
        )

        # 現在の日付をyyyyMMdd形式の整数にする
        today_int = int(
            datetime.now().strftime("%Y%m%d")
        )

        # 生年月日をyyyyMMdd形式の整数にする
        birth_int = int(
            birth_date.strftime("%Y%m%d")
        )

        # 未来の日付は入力不可
        if birth_date.date() > datetime.now().date():
            raise ValueError

        # 現在日付と生年月日の差の絶対値
        diff = abs(today_int - birth_int)

        # 名前の文字数を掛け算
        index = (diff * len(name)) % 5

        # 占い結果を取得
        uranai_rank = results_table[index]

        # 結果に対応したメッセージ
        message = messages[uranai_rank]

    except ValueError:

        # 入力不備の場合
        uranai_rank = 1
        message = "入力不備で占えませんでした"

    # 結果画面を表示
    return render_template(
        "uranai_play.html",
        name=name,
        uranai_rank=uranai_rank,
        message=message
    )


# ==============================
# 6. アプリ起動
# ==============================
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8888,
        debug=True
    )
