# Python 期末考上機實作

- 班級：行銷系二年級
- 姓名：曾苡瑄
- 學號：D1446260

## 檔案
- `D1446260_final.py`：完整 Python 程式，包含兩個指定函式及四組測試。
- `執行結果.txt`：四組測試的實際執行輸出與短說明。

## 執行方式
使用 Python 3，在終端機切換到檔案所在資料夾後執行：

```bash
python D1446260_final.py
```

也可以將 `.py` 檔上傳至 Google Colab 後執行。

## GitHub 上傳方式
1. 登入 https://github.com/ 。
2. 點右上角 `+`，選擇 `New repository`。
3. Repository name 可填 `D1446260-python-final`。
4. 選擇 `Public`（若老師要求公開），勾選 `Add a README file`，再按 `Create repository`。
5. 在新 Repository 頁面按 `Add file` → `Upload files`。
6. 將 `D1446260_final.py`、`執行結果.txt` 和本 `README.md` 拖曳上傳。
7. 在頁面下方按 `Commit changes`。
8. 上傳完成後，複製瀏覽器網址列的 Repository 網址作為 GitHub Repository 連結。
9. 若老師要求「程式連結」，打開 `D1446260_final.py`，複製該檔案頁面的網址；不要只貼 Repository 首頁。

## 本次實作重點
- CTR = clicks / impressions；曝光為 0 時為 `None`。
- CPA = cost / orders；訂單為 0 時為 `None`。
- 每筆廣告依題目指定順序分類。
- 整體 CTR、CPA 以總數計算，不平均各廣告指標。
- 測試一至測試四每次都重新初始化統計資料。
