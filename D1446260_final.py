# 班級：行銷系二年級
# 姓名：曾苡瑄
# 學號：D1446260
# Python 期末考上機實作：廣告成效分析與投放建議

ads = [
    {"campaign": " A_Search ", "impressions": 1000,
     "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000,
     "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0,
     "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500,
     "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000,
     "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000,
     "clicks": 0, "cost": 0, "orders": 0},
]


def calc_metrics(impressions, clicks, cost, orders):
    """計算 CTR 與 CPA；分母為 0 時回傳 None。"""
    ctr = clicks / impressions if impressions != 0 else None
    cpa = cost / orders if orders != 0 else None
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    """依題目指定順序回傳唯一一種投放建議。"""
    if impressions == 0:
        return "尚無曝光"
    elif ctr is not None and ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    elif ctr is not None and ctr >= ctr_min:
        return "觀察轉換"
    else:
        return "換素材"


def analyze(data, ctr_min=0.03, cpa_limit=100, test_name="測試"):
    """依來源順序分析資料，並印出逐筆結果與整體摘要。"""
    # 每次測試都重新初始化統計資料
    categories = {
        "尚無曝光": 0,
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0
    }
    scale_up_list = []
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    print("=" * 58)
    print(test_name)
    print(f"門檻：CTR_MIN={ctr_min:.2f}（{ctr_min:.2%}），CPA_LIMIT={cpa_limit:.2f}")
    print("-" * 58)

    for ad in data:
        # 清理名稱，但不修改原始 ads
        name = ad["campaign"].strip().lower()
        impressions = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        suggestion = decide(impressions, ctr, cpa, ctr_min, cpa_limit)

        categories[suggestion] += 1
        if suggestion == "加碼":
            scale_up_list.append(name)

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders

        ctr_text = f"{ctr:.2%}" if ctr is not None else "NA"
        cpa_text = f"{cpa:.2f}" if cpa is not None else "NA"
        print(f"{name} CTR={ctr_text} CPA={cpa_text} 建議={suggestion}")

    # 整體指標必須以總數計算，不可平均個別廣告指標
    overall_ctr = (
        total_clicks / total_impressions
        if total_impressions != 0 else None
    )
    overall_cpa = (
        total_cost / total_orders
        if total_orders != 0 else None
    )

    overall_ctr_text = f"{overall_ctr:.2%}" if overall_ctr is not None else "NA"
    overall_cpa_text = f"{overall_cpa:.2f}" if overall_cpa is not None else "NA"

    print("-" * 58)
    print(f"廣告數：{len(data)}")
    print("分類筆數：" + "、".join(
        f"{name}={count}" for name, count in categories.items()
    ))
    print(f"加碼名單：{scale_up_list}")
    print(
        f"四項總數：總曝光={total_impressions}、總點擊={total_clicks}、"
        f"總花費={total_cost}、總訂單={total_orders}"
    )
    print(f"整體 CTR={overall_ctr_text}、整體 CPA={overall_cpa_text}")
    print(f"分類筆數合計：{sum(categories.values())}")
    print()


if __name__ == "__main__":
    # 測試一：完整資料，基本門檻
    analyze(ads, ctr_min=0.03, cpa_limit=100, test_name="測試一：完整 ads")

    # 測試二：完整資料，只提高 CTR 門檻
    analyze(ads, ctr_min=0.04, cpa_limit=100, test_name="測試二：CTR_MIN 改為 0.04")

    # 測試三：只有零曝光的第三筆資料；不覆寫原始 ads
    analyze([ads[2]], ctr_min=0.03, cpa_limit=100, test_name="測試三：[ads[2]]")

    # 測試四：空資料
    analyze([], ctr_min=0.03, cpa_limit=100, test_name="測試四：空資料")

    print("短說明")
    print("1. 零訂單時 CPA 的分母為 0，數學上無法計算，因此應回傳 None 並顯示 NA，不能當成 0。")
    print("2. 測試二只有 a_search 的建議改變：由「加碼」改為「換素材」。")
    print("   原因：其 CTR 為 3.00%，測試一門檻為 3%，符合；測試二門檻提高至 4%，不再符合。")
