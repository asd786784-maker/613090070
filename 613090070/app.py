from flask import Flask, render_template, request

app = Flask(__name__)


def analyze_budget(income, food, transport, entertainment, other):
    total_expense = food + transport + entertainment + other
    balance = income - total_expense

    if income > 0:
        saving_rate = round((balance / income) * 100, 1)
        expense_rate = round((total_expense / income) * 100, 1)
    else:
        saving_rate = 0
        expense_rate = 0

    if balance >= 5000:
        status = "財務狀況良好"
        advice = "本月收支狀況很不錯，可以持續維持目前的消費習慣，也可以考慮固定存下一部分金額。"
        level = "good"
    elif balance >= 2000:
        status = "收支狀況穩定"
        advice = "目前還有剩餘金額，建議可以稍微減少娛樂或非必要支出，提高儲蓄能力。"
        level = "normal"
    elif balance >= 0:
        status = "剩餘金額偏少"
        advice = "本月剩餘金額較少，建議重新檢查餐費、娛樂費與其他支出，避免月底不夠用。"
        level = "warning"
    else:
        status = "本月已經超支"
        advice = "目前支出已超過收入，建議先減少非必要消費，並重新規劃下個月的生活費預算。"
        level = "danger"

    return {
        "income": int(income),
        "food": int(food),
        "transport": int(transport),
        "entertainment": int(entertainment),
        "other": int(other),
        "total_expense": int(total_expense),
        "balance": int(balance),
        "saving_rate": saving_rate,
        "expense_rate": expense_rate,
        "status": status,
        "advice": advice,
        "level": level,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            income = float(request.form.get("income", 0))
            food = float(request.form.get("food", 0))
            transport = float(request.form.get("transport", 0))
            entertainment = float(request.form.get("entertainment", 0))
            other = float(request.form.get("other", 0))

            values = [income, food, transport, entertainment, other]
            if any(value < 0 for value in values):
                error = "輸入金額不可小於 0，請重新輸入。"
            elif income == 0:
                error = "每月收入不可為 0，請輸入正確金額。"
            else:
                result = analyze_budget(income, food, transport, entertainment, other)
        except ValueError:
            error = "請輸入正確的數字金額。"

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=False)