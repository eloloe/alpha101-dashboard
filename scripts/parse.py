import os
import re
import json

def categorize(factor_id, code):
    ind_neutralized_list = [48, 56, 58, 59, 63, 67, 69, 70, 76, 79, 80, 82, 87, 89, 90, 91, 93, 97, 100]
    num_str = re.sub(r'[^0-9]', '', factor_id)
    if not num_str:
        return "Unknown"
    num_id = int(num_str)
    
    if num_id in ind_neutralized_list or 'IndClass' in code:
        return "Industry Neutralized"
    elif 'mcorr' in code or 'mcovar' in code or 'correlation' in code.lower() or 'covariance' in code.lower() or 'vol' in code.lower():
        return "Price-Volume Correlation"
    elif 'delta' in code.lower() or 'mfirst' in code.lower() or 'close - mfirst' in code:
        return "Momentum & Trend"
    elif 'mstd' in code.lower() or 'mmax' in code.lower() or 'mmin' in code.lower() or 'stddev' in code.lower() or 'ts_min' in code.lower() or 'ts_max' in code.lower():
        return "Volatility & Range"
    else:
        return "Cross-Sectional Rank"

def parse_factors_from_files(files, output_path):
    content = ""
    for file in files:
        with open(file, "r", encoding="utf-8") as f:
            content += f.read() + "\n"

    factors = []
    
    # Matches block:
    # //alpha 1
    # //formula comment
    # 
    # def WQAlpha1(...) { ... }
    
    pattern = re.compile(
        r'//alpha\s+(\d+)\n'
        r'(//.*?)\n\n'
        r'(def\s+WQAlpha\d+\(.*?\{.*?\})',
        re.DOTALL | re.IGNORECASE
    )
    
    matches = pattern.findall(content)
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

    # Sort numerically
    factors.sort(key=lambda x: int(re.sub(r'[^0-9]', '', x['id'])))
    
    print(f"Extracted {len(factors)} factors.")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(factors, f, indent=4)
        
if __name__ == "__main__":
    FILES = ["/Users/tsaojun/Desktop/alpha101/data/raw_1.txt", "/Users/tsaojun/Desktop/alpha101/data/raw_2.txt"]
    OUT = "/Users/tsaojun/Desktop/alpha101/data/factors.json"
    parse_factors_from_files(FILES, OUT)
