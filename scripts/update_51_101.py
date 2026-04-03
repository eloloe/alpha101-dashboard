import json

new_desc = {
    "Alpha 51": "長短期趨勢差。趨勢明顯下滑 → 做多（反轉）。否則跟隨短期價格",
    "Alpha 52": "低價極值變化。長短期報酬差。成交量強度。捕捉底部反轉",
    "Alpha 53": "收盤在區間（high-low）的位置變化。偏向上/下的轉變。判斷買賣壓力",
    "Alpha 54": "open、close 與 high-low 的非線性比例。強化極端價格差異。偵測異常行情",
    "Alpha 55": "價格在區間位置 × 成交量。價量關係異常 → 反轉",
    "Alpha 57": "close 與 VWAP 偏離。再用「最近高點位置」平滑。捕捉偏離修正",
    "Alpha 60": "價格在區間中的位置 × volume。減去近期極值。判斷強弱轉折",
    "Alpha 61": "VWAP 相對低點。vs VWAP 與長期成交量的相關性。判斷資金主導程度",
    "Alpha 62": "VWAP 與量的關係。vs 價格結構（open / high / low）。判斷價格是否合理",
    "Alpha 64": "open+low vs volume correlation。vs 價格變化。多維度價量判斷",
    "Alpha 65": "VWAP/open 與成交量關係。vs open 的位置。判斷開盤定價是否合理",
    "Alpha 66": "VWAP 變化（動能）。價格相對位置。綜合短期偏離",
    "Alpha 68": "high 與成交量（短期）。vs 價格變動。捕捉資金推動行情",
    "Alpha 71": "兩組訊號取最大值。價格與成交量關係。價格偏離 VWAP。選最強訊號",
    "Alpha 72": "中價（high+low）與成交量。vs VWAP 與 volume ranking。比值型 alpha",
    "Alpha 73": "VWAP 變動。vs open/low 的變動。捕捉價格結構變化",
    "Alpha 74": "close 與長期成交量。vs 價格與 volume rank correlation。判斷趨勢與資金一致性",
    "Alpha 75": "VWAP 與 volume correlation。vs low 與長期 volume。比較不同資金訊號",
    "Alpha 77": "價格偏離 VWAP。vs 價格與成交量關係。取較弱訊號（min）",
    "Alpha 78": "low/VWAP 與成交量。再用次方強化。非線性價量關係",
    "Alpha 81": "VWAP 與 volume 的複雜組合（log + product）。vs 簡單價量關係。判斷市場結構",
    "Alpha 83": "價格區間寬度。× 成交量。÷ VWAP 偏離。捕捉波動與資金",
    "Alpha 84": "VWAP vs 過去高點。用價格變化做 power。非線性動能",
    "Alpha 85": "high/close 與成交量。價格 ranking。多層 correlation",
    "Alpha 86": "close 與成交量。vs 價格位置（open/close vs VWAP）。判斷價格合理性",
    "Alpha 88": "open/low vs high/close。價格與成交量關係。多面向價格結構",
    "Alpha 92": "價格位置條件判斷。low 與成交量關係。取較弱訊號",
    "Alpha 94": "VWAP vs 低點。× VWAP 與成交量 correlation。非線性結合",
    "Alpha 95": "open vs 低點。vs 價量 correlation（平方）。判斷價格位置",
    "Alpha 96": "VWAP 與 volume correlation。vs 價格與成交量的極值位置。取較強訊號",
    "Alpha 98": "VWAP 與短期成交量。− open 與成交量 correlation。差分型 alpha",
    "Alpha 99": "中價（high+low）與長期成交量。vs low 與 volume。比較兩種價量關係",
    "Alpha 101": "(close - open) / (high - low)。當日價格在區間的位置。最基礎的 price action"
}

with open('/Users/tsaojun/Desktop/alpha101/data/factors.json', 'r', encoding='utf-8') as f:
    factors = json.load(f)

for factor in factors:
    if factor['id'] in new_desc:
        factor['description_zh'] = new_desc[factor['id']]

with open('/Users/tsaojun/Desktop/alpha101/data/factors.json', 'w', encoding='utf-8') as f:
    json.dump(factors, f, ensure_ascii=False, indent=4)
