import os
import re
import json

LOG_PATH = "/Users/tsaojun/.gemini/antigravity/brain/e4714ca7-3217-48dd-82a9-7f7b731615d6/.system_generated/logs/overview.txt"
OUTPUT_PATH = "/Users/tsaojun/Desktop/alpha101/data/factors.json"

def categorize(factor_id, code):
    # Rule based categorization
    ind_neutralized_list = [48, 56, 58, 59, 63, 67, 69, 70, 76, 79, 80, 82, 87, 89, 90, 91, 93, 97, 100]
    num_id = int(re.sub(r'[^0-9]', '', factor_id))
    
    if num_id in ind_neutralized_list or 'IndClass' in code:
        return "Industry Neutralized"
    elif 'mcorr' in code or 'mcovar' in code or 'correlation' in code.lower() or 'covariance' in code.lower() or 'vol' in code.lower():
        if 'vwap' in code.lower() or 'close' in code.lower() or 'open' in code.lower() or 'high' in code.lower() or 'low' in code.lower():
             return "Price-Volume Correlation"
        else:
             return "Price-Volume Correlation" 
    elif 'delta' in code.lower() or 'mfirst' in code.lower() or 'close - mfirst' in code:
        return "Momentum & Trend"
    elif 'mstd' in code.lower() or 'mmax' in code.lower() or 'mmin' in code.lower() or 'stddev' in code.lower() or 'ts_min' in code.lower() or 'ts_max' in code.lower():
        return "Volatility & Range"
    else:
        return "Cross-Sectional Rank"

def parse_overview():
    with open(LOG_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # Find the start
    start_str = "//1. factors without industry neutralization"
    idx = content.find(start_str)
    if idx == -1:
        print("Could not find factors section.")
        return
    text = content[idx:]
    
    # Extract block of factors
    # Patterns look like:
    # //alpha 1
    # //formula
    # 
    # def WQAlpha1(close){
    #    ...
    # }
    
    factors = []
    
    # regex matching block
    pattern = re.compile(
        r'//alpha\s+(\d+)\n'                    # match alpha id
        r'(//.*?)\n\n'                          # match formula comment
        r'(def\s+WQAlpha\d+\(.*?\{.*?\})',      # match function block
        re.DOTALL
    )
    
    matches = pattern.findall(text)
    for match in matches:
        alpha_num = match[0].strip()
        formula_comment = match[1].strip()
        code = match[2].strip()
        
        factor_id = f"Alpha {alpha_num}"
        cat = categorize(factor_id, code)
        
        factors.append({
            "id": factor_id,
            "category": cat,
            "formula_comment": formula_comment,
            "dolphindb_code": code
        })

    print(f"Extracted {len(factors)} factors.")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(factors, f, indent=4)
        
if __name__ == "__main__":
    parse_overview()
