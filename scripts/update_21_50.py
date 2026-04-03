import json

new_desc = {
    "Alpha 21": "短期均價 vs 長期均價＋波動。判斷價格是否過熱或過冷。搭配成交量決定方向",
    "Alpha 22": "高價與成交量相關性的變化。波動越大權重越高。捕捉價量關係轉折",
    "Alpha 23": "當前 high 是否高於長期平均。若過高 → 做反轉。屬於 overbought 訊號",
    "Alpha 24": "長期趨勢變化（100天）。趨勢弱 → 用均值回歸。趨勢強 → 用短期動能",
    "Alpha 25": "報酬 × 成交量 × VWAP × 高低差。綜合資金與價格壓力。捕捉拋售或追價行為",
    "Alpha 26": "volume 與 high 的排序相關性。取短期最大值。捕捉極端資金推動行情",
    "Alpha 27": "volume 與 VWAP 的相關性。高相關 → 過度一致 → 反轉。低相關 → 正常 → 順勢",
    "Alpha 28": "成交量（流動性）與 low 的關係。再加上中間價與收盤價差。判斷價格是否偏離合理區間",
    "Alpha 29": "多層 rank + log + min。搭配短期反向報酬。捕捉極端價格行為",
    "Alpha 30": "連續價格方向（3日）。搭配成交量比例。趨勢強度 × 資金支持",
    "Alpha 31": "長期趨勢（decay）。短期價格變動。流動性與低價相關性。多因子融合",
    "Alpha 32": "短期均值回歸（7天）。長期 VWAP correlation（230天）。短期＋長期結合",
    "Alpha 33": "開盤 vs 收盤。當日價格方向。簡單動能訊號",
    "Alpha 34": "短期 vs 中期波動比。價格變動。捕捉波動結構變化",
    "Alpha 35": "成交量排名。價格區間位置。報酬排名。三者交互判斷",
    "Alpha 36": "超複合 alpha（加權）。價差、量、長期趨勢。多訊號融合模型",
    "Alpha 37": "開盤-收盤價差。長期 correlation（200天）。判斷價格結構",
    "Alpha 38": "長期價格排名。× 當日報酬（close/open）。趨勢 + 當日強度",
    "Alpha 39": "7日動能。× volume decay。× 長期報酬。趨勢強弱結合",
    "Alpha 40": "high 波動。× high-volume correlation。波動＋資金行為",
    "Alpha 41": "幾何平均價（high × low）。與 VWAP 比較。判斷價格偏離",
    "Alpha 42": "VWAP vs close。比例形式。價格相對位置",
    "Alpha 43": "成交量強度（vs ADV）。× 價格反向動能。高量下的反轉",
    "Alpha 44": "high 與 volume rank correlation。高價＋高量 → 過熱。反轉",
    "Alpha 45": "長期均價（delay）。× 價量關係。× 價格趨勢一致性。多重條件",
    "Alpha 46": "長短期趨勢差。判斷趨勢加速或減速。動能 or 反轉切換",
    "Alpha 47": "價格倒數（低價股偏好）。× volume。× 高價區間位置。− VWAP變化。綜合資金＋價格",
    "Alpha 49": "趨勢變化強度（長短期）。強反轉 → 做多。否則跟隨短期價格",
    "Alpha 50": "volume vs VWAP correlation。取極值。捕捉過度一致行為"
}

with open('/Users/tsaojun/Desktop/alpha101/data/factors.json', 'r', encoding='utf-8') as f:
    factors = json.load(f)

for factor in factors:
    if factor['id'] in new_desc:
        factor['description_zh'] = new_desc[factor['id']]

with open('/Users/tsaojun/Desktop/alpha101/data/factors.json', 'w', encoding='utf-8') as f:
    json.dump(factors, f, ensure_ascii=False, indent=4)
