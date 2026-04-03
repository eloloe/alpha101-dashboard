import json

new_desc = {
    "Alpha 1": "利用價格或波動的極值。捕捉極端行情後的均值回歸",
    "Alpha 2": "成交量變化 vs 當日報酬的相關性。價量不一致 → 反轉訊號",
    "Alpha 3": "開盤價與成交量的相關性。高開配高量通常代表過度反應 → 反轉",
    "Alpha 4": "低價的時間序列排名。近期低點極端 → 反彈機率高",
    "Alpha 5": "開盤價與 VWAP 偏離。價格偏離市場均價 → 修正（回歸）",
    "Alpha 6": "開盤價與成交量的相關性。價格變動若無量支持 → 假訊號",
    "Alpha 7": "高成交量時使用動能。低成交量時直接偏空（避免噪音）",
    "Alpha 8": "價格與報酬的變化（加速度概念）。捕捉趨勢變化的加速或減速",
    "Alpha 9": "判斷連續上漲或下跌。趨勢市場用 momentum，震盪市場用反轉",
    "Alpha 10": "Alpha 9 的排名版本。用 cross-sectional rank 提高穩定性",
    "Alpha 11": "VWAP 偏離 + 成交量變化。價格偏離且量放大 → 資金行為訊號",
    "Alpha 12": "成交量變動方向 × 價格反向。放量下跌可能是吸籌 → 看多",
    "Alpha 13": "價格與成交量的共變異數。判斷價量關係是否支持趨勢",
    "Alpha 14": "報酬變化 × 價量關係。沒有量支持的動能較不可靠",
    "Alpha 15": "高價與成交量的短期相關性。高點伴隨高量 → 過熱風險",
    "Alpha 16": "價格（high）與成交量的共變異數。類似 Alpha 13，強化價量分析",
    "Alpha 17": "價格趨勢 + 加速度 + 成交量。多因子結合的進階動能訊號",
    "Alpha 18": "波動 + 當日價差 + 價格相關性。市場不穩定時產生反轉機會",
    "Alpha 19": "長期報酬 + 短期價格變化。結合長期趨勢與短期反轉",
    "Alpha 20": "開盤價相對昨日高低收。判斷市場情緒與開盤定位"
}

with open('/Users/tsaojun/Desktop/alpha101/data/factors.json', 'r', encoding='utf-8') as f:
    factors = json.load(f)

for factor in factors:
    if factor['id'] in new_desc:
        factor['description_zh'] = new_desc[factor['id']]

with open('/Users/tsaojun/Desktop/alpha101/data/factors.json', 'w', encoding='utf-8') as f:
    json.dump(factors, f, ensure_ascii=False, indent=4)
