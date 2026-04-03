import json
import os

FACTORS_FILE = "data/factors.json"
P1_FILE = "scripts/translations_part1.json"
P2_FILE = "scripts/translations_part2.json"
P3_FILE = "scripts/translations_part3.json"

CATEGORY_TRANSLATION = {
    "Cross-Sectional Rank": "橫截面排序",
    "Industry Neutralized": "行業中性化",
    "Momentum & Trend": "動能與趨勢",
    "Price-Volume Correlation": "價量相關性",
    "Volatility & Range": "波動與區間"
}

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def run():
    factors = load_json(FACTORS_FILE)
    
    t1 = load_json(P1_FILE)
    t2 = load_json(P2_FILE)
    t3 = load_json(P3_FILE)
    
    # Merge translations
    translations = {}
    translations.update(t1)
    translations.update(t2)
    translations.update(t3)
    
    for factor in factors:
        factor_id = factor["id"]
        # Add description
        if factor_id in translations:
            factor["description_zh"] = translations[factor_id]
        else:
            factor["description_zh"] = "暫無中文說明。"
            
        # Translate category
        old_cat = factor["category"]
        if old_cat in CATEGORY_TRANSLATION:
            factor["category"] = CATEGORY_TRANSLATION[old_cat]

    with open(FACTORS_FILE, "w", encoding="utf-8") as f:
        json.dump(factors, f, ensure_ascii=False, indent=4)
        
    print(f"Successfully updated {len(factors)} factors.")

if __name__ == "__main__":
    run()
