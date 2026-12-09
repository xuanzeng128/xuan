# HW11 Python 語法觀念：數位行銷隨堂實作
# 姓名：曾苡瑄
# 學號：D1446260

# 共用學號輸入設定
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 第三題：折扣碼轉換報表
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2, "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0, "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)}
]

# 測試一
print("\\n===== 第三題／測試一 =====")
print("學號", student_id, "R6設定:", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    orders = None
    rate = None

    if record["raw_orders"] is None:
        status = "缺漏"
        counts["缺漏"] += 1
    else:
        try:
            orders = int(record["raw_orders"])
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
        else:
            if orders < 0 or orders > record["visits"]:
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += record["visits"]
                total_orders += orders
                if record["visits"] == 0:
                    rate = None
                else:
                    rate = orders / record["visits"]

    print(record["id"], "狀態:", status, "兌換次數:", orders, "單筆轉換率:", rate)

if total_visits == 0:
    total_rate = None
else:
    total_rate = total_orders / total_visits

print("分類筆數:", counts)
print("四類合計:", counts["有效"] + counts["缺漏"] + counts["格式錯誤"] + counts["範圍錯誤"])
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("有效資料加總轉換率:", total_rate)

# 測試二：依題目更正 R6 到站人次，統計全部重新歸零
records[5]["visits"] = 3
print("\\n===== 第三題／測試二 =====")
print("學號", student_id, "R6設定:", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    orders = None
    rate = None

    if record["raw_orders"] is None:
        status = "缺漏"
        counts["缺漏"] += 1
    else:
        try:
            orders = int(record["raw_orders"])
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
        else:
            if orders < 0 or orders > record["visits"]:
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += record["visits"]
                total_orders += orders
                if record["visits"] == 0:
                    rate = None
                else:
                    rate = orders / record["visits"]

    print(record["id"], "狀態:", status, "兌換次數:", orders, "單筆轉換率:", rate)

if total_visits == 0:
    total_rate = None
else:
    total_rate = total_orders / total_visits

print("分類筆數:", counts)
print("四類合計:", counts["有效"] + counts["缺漏"] + counts["格式錯誤"] + counts["範圍錯誤"])
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("有效資料加總轉換率:", total_rate)
