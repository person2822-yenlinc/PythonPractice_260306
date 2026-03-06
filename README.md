# 📈 全球資產投資組合掃描器 (Global Portfolio Scanner)

這是一個基於 Python 開發的互動式終端機應用程式。使用者可以動態輸入持有的美股與台股部位，程式將自動透過 Yahoo Finance API 抓取最新股價與 USD/TWD 即時匯率，並計算出各市場的獨立損益與全球資產的台幣總結算。

## ✨ 核心功能 (Features)

* **動態互動輸入**：透過終端機引導，隨時隨地即時建立觀察清單與輸入持股成本。
* **跨市場雙軌計算**：自動辨識美股 (USD) 與台股 (TWD) 標的，並將兩者的成本、損益與投資報酬率 (ROI) 獨立結算。
* **即時報價與匯率換算**：串接 `yfinance` 抓取最新日 K 線收盤價，並同步獲取 USD/TWD 即時匯率，將外幣資產自動換算為台幣進行總體檢。
* **高穩定例外處理 (Error Handling)**：具備嚴謹的防呆機制，能精準攔截輸入格式錯誤 (`ValueError`)、無效股票代號或 API 缺漏 (`KeyError`, `IndexError`)，確保系統運行不中斷。

## 🛠️ 技術棧 (Tech Stack)

* **開發語言**: Python 3
* **外部套件**: `yfinance` (Yahoo Finance API)

## 🚀 快速啟動 (Quick Start)

1. **安裝環境依賴**:
   請確認您的開發環境中已安裝 `yfinance` 套件：
   ```bash
   pip install yfinance