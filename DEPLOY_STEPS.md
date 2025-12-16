# Streamlit Cloud 部署步驟指南

## 第一步：準備 Git 倉庫

### 1.1 初始化 Git（如果還沒有）

在 PowerShell 中執行：

```powershell
cd e:\MAEOS
git init
git add .
git commit -m "Initial commit: 澳創 MACIS v0.2"
```

⚠️ **重要提醒**：`.gitignore` 已配置為排除 `start.ps1`，因為它包含你的 API Key。請不要手動將 `start.ps1` 添加到 git！

### 1.2 檢查將要提交的文件

```powershell
git status
```

應該看到：
- ✅ `app.py`
- ✅ `requirements.txt`
- ✅ `.streamlit/config.toml`
- ✅ `.gitignore`
- ✅ `README.md`
- ✅ `golden_style.txt`
- ✅ `economic_style.txt`
- ✅ `entertainment_style.txt`
- ❌ `start.ps1`（不應該出現在這裡）

---

## 第二步：創建 GitHub 倉庫

### 2.1 在 GitHub 上創建新倉庫

1. 訪問：https://github.com/new
2. 填寫倉庫信息：
   - **Repository name**: `macis`（或其他名稱）
   - **Description**: "澳創 MACIS - 新聞重寫工具"
   - **Visibility**: 
     - ✅ **Public**（推薦，Streamlit Cloud 免費版需要公開倉庫）
     - 或 **Private**（如果選擇私有，需要 Streamlit Cloud 付費版）
   - ⚠️ **不要**勾選 "Initialize with README"（因為你已經有文件了）
3. 點擊 "Create repository"

### 2.2 連接本地倉庫並推送

GitHub 會顯示推送命令，在 PowerShell 中執行：

```powershell
# 添加遠程倉庫（替換 YOUR_USERNAME 為你的 GitHub 用戶名）
git remote add origin https://github.com/YOUR_USERNAME/macis.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

如果需要登錄，會提示你輸入 GitHub 用戶名和 Personal Access Token（不是密碼）。

---

## 第三步：在 Streamlit Cloud 部署

### 3.1 訪問 Streamlit Cloud

1. 訪問：https://share.streamlit.io/
2. 點擊 "Sign in with GitHub"
3. 授權 Streamlit Cloud 訪問你的 GitHub 賬號

### 3.2 創建新應用

1. 點擊 "New app" 按鈕
2. 填寫部署信息：
   - **Repository**: 選擇你剛創建的 `macis` 倉庫
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL**（可選）: 自動生成或自定義，例如：`macis-app`
3. 點擊 "Advanced settings"

### 3.3 設置環境變量

在 "Advanced settings" 中，添加環境變量：

**Name**: `DEEPSEEK_API_KEY`  
**Value**: `sk-6729990b2326421eaeb94f7c4d4db7e6`

⚠️ **安全提示**：這個 API Key 只在 Streamlit Cloud 後台顯示，不會出現在公開代碼中。

4. 點擊 "Deploy" 按鈕

### 3.4 等待部署

部署過程約 2-5 分鐘，你會看到：
- "Building..." 階段
- "Deploying..." 階段
- 最終顯示 "App is live!"

### 3.5 獲取公開鏈接

部署完成後，你會得到一個公開 URL，例如：
```
https://macis-app.streamlit.app
```

**這就是你的公開網址！** 你可以分享給任何人訪問。

---

## 第四步：測試和更新

### 測試應用
1. 訪問你的公開 URL
2. 測試所有功能是否正常
3. 確認 API Key 正常工作

### 更新應用
當你修改代碼後：

```powershell
git add .
git commit -m "描述你的更改"
git push origin main
```

Streamlit Cloud 會自動檢測更新並重新部署（通常 1-2 分鐘）。

---

## 常見問題

### Q: 部署失敗怎麼辦？
- 檢查 `requirements.txt` 是否正確
- 確認所有必需文件都已提交（特別是風格文件 `.txt`）
- 查看 Streamlit Cloud 的錯誤日誌

### Q: API Key 在哪裡設置？
- 在 Streamlit Cloud 的 "Manage app" → "Settings" → "Secrets"
- 或者部署時的 "Advanced settings"

### Q: 如何更改應用 URL？
- 在 Streamlit Cloud 的 "Manage app" → "Settings" → "General"
- 可以修改 "App URL"

### Q: 如何查看應用日誌？
- 在 Streamlit Cloud 點擊 "Manage app" → "Logs"

---

## 安全檢查清單

- ✅ API Key 不在代碼中
- ✅ API Key 通過環境變量設置
- ✅ `start.ps1` 在 `.gitignore` 中
- ✅ 倉庫公開設置正確

---

完成以上步驟後，你的應用就可以被全世界訪問了！🎉
