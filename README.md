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
