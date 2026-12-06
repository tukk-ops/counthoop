# counthoop
# CountHoop 籃球數據統計

CountHoop 是一個用於籃球比賽記分的網頁工具。你可以建立 A、B 兩隊的球員名單，記錄每位球員的比賽數據，並下載 CSV 報表。

## 安裝與啟動

在專案根目錄（有 `app.py` 的資料夾）執行：

```bash
python -m pip install -r requirements.txt
python -m flask --app app run
```

瀏覽器請開啟 [http://127.0.0.1:5000/](http://127.0.0.1:5000/)，讓表單能透過 Flask API 儲存資料。前端從 CDN 載入 Vue 與 Bootstrap，瀏覽器需要網路連線。

## 記錄比賽

1. 名單空白時，輸入球員號碼、姓名，選擇 A 隊或 B 隊，按「新增球員」。輸入完名單後，按「開始記錄」。已有名單時，會直接顯示統計畫面。
2. 在上方選擇球員和數據類別，再按 `+1` 或 `−1`。也可以用個別球員欄位旁的加減按鈕。
3. 投進一球會同時增加對應的出手數。若進球登記有誤，請在「進球」類別按 `−1`，系統會同步扣回該次出手與得分。「出手」類別的扣減用於修正投失次數，各項計數最低為 0。
4. 按「匯出 CSV 報表」下載 `stats.csv`，內容包含得分、籃板、助攻、命中率等統計。

## 程式結構

| 檔案 | 用途 |
| --- | --- |
| `app.py` | 建立 Flask 應用物件，定義球員與數據 API，並使用 pandas 產生 CSV。 |
| `templates/index.html` | 使用 Vue 管理畫面狀態，以及共用的球員數據加減組件。 |
| `players.json` | 存放球員名單及目前的比賽紀錄。 |
| `requirements.txt` | 列出 Python 套件及版本。 |
| `test_app.py` | 驗證扣減投籃數據時，其他類別的紀錄正確保留。 |

在 `app.py` 中，`Flask(__name__)` 會建立 `app` 實例。`app.route()` 將網址與處理函式對應起來。例如 `POST /api/update` 會進入 `update_stat()`，根據球員 ID、欄位及增減值更新紀錄。`load_data()` 和 `save_data()` 負責讀寫與 `app.py` 同目錄的 JSON 檔案。

## 執行測試

```bash
python -m unittest test_app
```
