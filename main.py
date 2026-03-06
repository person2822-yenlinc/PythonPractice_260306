import yfinance as yf

my_portfolio = []

print("=== 歡迎使用投資損益小幫手 ===")
print("請依照提示輸入您的持股資訊（輸入 DONE 即可結束輸入並開始計算）\n")

# input data
while True:
    symbol = input("請輸入股票代號 (台股請輸入XXXX.TW或直接輸入美股代號，輸入 DONE 進行下一步): ").upper()

    if symbol == "DONE":
        print("\n資料輸入完畢！準備開始結算...")
        break
    try:
        # 使用 float() 將輸入的文字轉成帶有小數點的數字
        buy_price = float(input(f"請輸入 {symbol} 的購買單價: "))
        shares = int(input(f"請輸入 {symbol} 的持有股數(台股一張等於1000股): "))

        # package to dictionary
        my_portfolio.append({
            "symbol": symbol,
            "buy_price": buy_price,
            "shares": shares
        })
        print(f"已將 {shares} 股的 {symbol} (成本: {buy_price}) 加入清單！\n")

    except ValueError:
        # 防呆
        print("格式錯誤！價格和股數必須是數字，請重新輸入這檔股票。\n")

# query and calculate
print("連線中，開始抓取最新股價...\n")
us_total_cost = 0
us_total_profit = 0
tw_total_cost = 0
tw_total_profit = 0

for stock in my_portfolio:
    symbol = stock['symbol']
    buy_price = stock['buy_price']
    shares = stock['shares']
    ticker = yf.Ticker(symbol)
    try:
        # 1. 抓取最近 1 天 (period="1d") 的歷史交易資料
        hist = ticker.history(period="1d")

        # 2. 防呆
        if hist.empty:
            raise KeyError

        # 3. 從資料表抓出「收盤價 (Close)」欄位最後一筆資料
        current_price = hist['Close'].iloc[-1]

        profit = (current_price - buy_price) * shares
        cost = buy_price * shares

        if symbol.endswith(".TW") or symbol.endswith(".TWO"):
            tw_total_cost += cost
            tw_total_profit += profit
            market = "台股 (TWD)"
        else:
            us_total_cost += cost
            us_total_profit += profit
            market = "美股 (USD)"

        if profit > 0:
            print(f"【{symbol}】買進: {buy_price} | 最新: {current_price:.2f} | 股數: {shares} | 獲利: +{profit:.2f} 元")
        else:
            print(f"【{symbol}】買進: {buy_price} | 最新: {current_price:.2f} | 股數: {shares} | 虧損: {profit:.2f} 元")

    except KeyError:
        print(f"找不到 {symbol} 的即時股價資料，請確認代號是否正確。")

# 查詢匯率
try:
    fx_hist = yf.Ticker("TWD=X").history(period="1d")
    usd_twd_rate = fx_hist['Close'].iloc[-1]
    print(f"\n成功取得最新 USD/TWD 匯率：{usd_twd_rate:.2f}")
except (KeyError, IndexError):
    usd_twd_rate = 32.0  # 防呆機制：如果 Yahoo 匯率 API 剛好卡住，使用預設值
    print(f"\n無法取得即時匯率，將使用預設匯率：{usd_twd_rate:.2f} 進行計算。")

# summary
print("【投資組合總結算】\n")

# 🇺🇸 美股結算區塊
if us_total_cost > 0:
    us_roi = (us_total_profit / us_total_cost) * 100
    print("【🇺🇸 美股部位 (單位: USD)】")
    print(f"投入成本： {us_total_cost:.2f}")
    if us_total_profit > 0:
        print(f"總體損益： +{us_total_profit:.2f} | 報酬率： +{us_roi:.2f} %\n")
    else:
        print(f"總體損益： {us_total_profit:.2f} | 報酬率： {us_roi:.2f} %\n")

# 🇹🇼 台股結算區塊
if tw_total_cost > 0:
    tw_roi = (tw_total_profit / tw_total_cost) * 100
    print("【🇹🇼 台股部位 (單位: TWD)】")
    print(f"投入成本： {tw_total_cost:.2f}")
    if tw_total_profit > 0:
        print(f"總體損益： +{tw_total_profit:.2f} | 報酬率： +{tw_roi:.2f} %\n")
    else:
        print(f"總體損益： {tw_total_profit:.2f} | 報酬率： {tw_roi:.2f} %\n")

# 全球資產總結算 (以台幣計價)
print("【全球資產總結算 (換算為 TWD)】")

# 將美股的成本與損益乘上匯率，再加上台股的數據
grand_total_cost = tw_total_cost + (us_total_cost * usd_twd_rate)
grand_total_profit = tw_total_profit + (us_total_profit * usd_twd_rate)

if grand_total_cost > 0:
    grand_roi = (grand_total_profit / grand_total_cost) * 100
    print(f"總投入成本： {grand_total_cost:.2f} 元")

    if grand_total_profit > 0:
        print(f"總綜合損益： +{grand_total_profit:.2f} 元")
        print(f"綜合報酬率： +{grand_roi:.2f} %")
    else:
        print(f"總綜合損益： {grand_total_profit:.2f} 元")
        print(f"綜合報酬率： {grand_roi:.2f} %")
else:
    print("無任何有效資產資料。")

print("\n==================================")
print("=== 系統關閉 ===")
