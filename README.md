# 2026 臺大 × 華南金融科技黑客松

小組私人專案：https://github.com/SPEFinTech/ntu-huanan-hackathon-2026

## 已驗證的 AWS 設定

- 區域：`us-west-2`
- Bedrock inference profile：`us.amazon.nova-micro-v1:0`
- Workshop CloudShell 已成功呼叫模型並取得 `OK`。
- 本機與每位組員的 AWS 登入需各自完成驗證。

## 在 Kiro 的終端機執行

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python bedrock_smoke.py --dry-run
```

完成主辦指定的 AWS 暫時憑證登入後執行以下指令；每次會使用少量 AWS 模型用量：

```bash
python bedrock_smoke.py
```

程式沿用 AWS SDK 的憑證來源，不需要在程式中填金鑰。`.env.example` 僅為設定範例，程式不會自動載入 `.env`。在 Workshop CloudShell 也可安裝相依套件後執行同一支程式。

## 組員協作

使用各自的 GitHub 帳號，取得此私人儲存庫權限後下載專案。每次修改前先同步，在個人分支修改並透過 Pull Request 合併。

```bash
git clone https://github.com/SPEFinTech/ntu-huanan-hackathon-2026.git
cd ntu-huanan-hackathon-2026
git switch -c feat/your-task
```

AWS／Kiro 個人密碼、驗證碼、活動碼與暫時憑證均不應放入儲存庫。主辦文件與專屬碼可放本機 `private/`，此目錄已排除版本追蹤。

## 期限（臺灣時間）

- 作品繳交：2026/12/4 17:30。
- AWS Workshop 環境清除：2026/12/4 21:00。
- 清除前另行匯出所需資料、部署設定及展示素材；GitHub 僅備份已提交並推送的檔案，不會自動備份 AWS 資源。

## HanaBridge AI 互動原型

在已設定 Workshop 暫時憑證的 Kiro 終端機執行：

```bash
source .venv/bin/activate
python app.py
```

開啟 http://127.0.0.1:8765 。伺服器僅接受本機連線；其他組員需要下載後在各自電腦啟動。

1. 使用內建日文模擬請款單，或上傳 UTF-8 `.txt`／貼上文字。首版不含 PDF 或圖片 OCR。
2. 可點「使用 Bedrock 解析」執行真實模型擷取；此動作將文件文字傳送 AWS 並產生少量模型用量。缺憑證或模型失敗會明確顯示錯誤，不會冒充解析成功。模型必須提供原文引句，沒有可核對引句的欄位保留空白，仍須人工確認。
3. 確認交易資訊、付款前確定可用的日圓與新增台幣預算，再進入試算。
4. 修改遠期報價、壓力匯率、費用或預算後按「重新計算」。可下載文字報告或透過瀏覽器列印為 PDF。

### 計算定義

匯率單位：TWD / JPY。淨曝險 `E = max(付款日圓 - 可用日圓, 0)`。

避險比例 `h`、遠期匯率 `F`、到期情境匯率 `S` 下，新增台幣支出為：

`E × [h × F + (1 − h) × S] + 固定費用（僅在 h > 0 且 E > 0 時）`

最低比例以使用者指定的壓力情境與預算求解，不是預測或一般化的最適投資建議。全額遠期仍超支時顯示無解。既有日圓歷史取得成本不計入「新增支出」。未納入信用額度、擔保品、提前解約、借款成本、跨期收支或銀行實際報價；所有案例為模擬。

報告由已計算的資料與固定模板產生，未聲稱由 LLM 撰寫。此版本未實作 Monte Carlo、VaR 或 CVaR。

### 驗證

```bash
python -m unittest discover -s tests -v
```

金融測試涵蓋 74% 基準、無解、自然避險、零曝險、固定費用、不利遠期報價、全額邊界與非法數值。

## 收款延遲事件（第二版）

在第二頁載入模擬日文郵件，核對金額／原收款日／新收款日及已成交遠期後，勾選並按「確認事件並重算」。也可透過 Bedrock 解析自訂郵件；未實測成功前不要將模擬預填宣稱為 AI 解析結果。

- 原收款 JPY 20,000,000 從 2027-03-01 延至 2027-03-31；設備款到期 2027-03-04，故橋接期為 27 天。
- 已成交 JPY 80,000,000 遠期按 0.215 TWD/JPY 到期實物交割，保留付款義務。
- 付款日新增 JPY 20,000,000 資金缺口，不將未來應收款視為消失。
- 橋接融資只補新增時間缺口，預期收款可抵本金，本息不足另外揭露。未比較完整同期間總成本，不排名最便宜方案；授信與協商均待確認。
- 事件確認後銀行報告以事件方案為主，避免把未成交原始避險建議與已成交遠期重複加總。撤回或修改欄位會使事件失效。
- 原型只支援單筆應收款與同日遠期交割，不支援超額避險／資金、自動執行交易或真實郵件連線。

GitHub 網頁備份為 `HanaBridge-prototype.zip`：下載後先解壓縮，還原 `web/`、`tests/` 與 Python 程式再啟動。
