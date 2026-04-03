import streamlit as st
import pandas as pd
import json
import os

# Page config
st.set_page_config(
    page_title="Alpha 因子儀表板",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a more premium look
st.markdown("""
    <style>
    .main .block-container {
        padding-top: 2rem;
    }
    .stCodeBlock {
        border-radius: 8px !important;
        overflow: hidden !important;
    }
    h1 {
        font-weight: 700;
        background: -webkit-linear-gradient(45deg, #4CAF50, #2E86C1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .logic-box {
        background-color: rgba(76, 175, 80, 0.1);
        border-left: 4px solid #4CAF50;
        padding: 10px 15px;
        margin-bottom: 15px;
        border-radius: 4px;
        font-size: 0.95rem;
        line-height: 1.5;
    }
    </style>
""", unsafe_allow_html=True)

# Load data directly on change without hard caching
def load_data():
    data_path = os.path.join("data", "factors.json")
    if not os.path.exists(data_path):
        return []
    with open(data_path, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    st.title("WorldQuant 101 Alpha 因子儀表板")
    st.markdown("一個極具質感的視覺化儀表板，助您探索並搜尋基於 **DolphinDB** 實作的 101 個 Alpha 因子。")

    factors = load_data()
    
    if not factors:
        st.error("找不到因子資料！請確認 data/factors.json 檔案是否存在。")
        return

    df = pd.DataFrame(factors)
    categories = df['category'].unique().tolist()
    
    # Sidebar Filtering
    with st.sidebar:
        st.header("🔍 篩選條件")
        search_query = st.text_input("搜尋 (名稱、邏輯或公式):", "")
        
        selected_cats = st.multiselect(
            "選擇因子類別",
            options=categories,
            default=categories
        )
        
        st.divider()
        st.metric(label="成功載入的因子總數", value=len(factors))
        
        # Display breakdown
        cat_counts = df['category'].value_counts()
        st.markdown("**各類別因子數量分佈:**")
        for cat, val in cat_counts.items():
            st.text(f"• {cat}: {val}")

    # Filter data
    filtered_df = df.copy()
    if selected_cats:
        filtered_df = filtered_df[filtered_df['category'].isin(selected_cats)]
    
    if search_query:
        search_query = search_query.lower()
        # Handle cases where description_zh might be missing
        filtered_df['description_zh'] = filtered_df['description_zh'].fillna('')
        
        filtered_df = filtered_df[
            filtered_df['id'].str.lower().str.contains(search_query) |
            filtered_df['formula_comment'].str.lower().str.contains(search_query) |
            filtered_df['dolphindb_code'].str.lower().str.contains(search_query) |
            filtered_df['description_zh'].str.lower().str.contains(search_query)
        ]

    st.subheader(f"目前顯示 {len(filtered_df)} 個因子")

    # Render Factors
    if len(filtered_df) == 0:
        st.warning("沒有符合搜尋條件的因子。")
    else:
        # Display in columns for better screen usage
        cols = st.columns(2)
        for i, row in filtered_df.iterrows():
            with cols[i % 2]:
                with st.expander(f"**{row['id']}** — {row['category']}", expanded=False):
                    
                    st.markdown(f"**💡 因子邏輯說明：**")
                    desc = row.get('description_zh', '無中文說明')
                    st.markdown(f'<div class="logic-box">{desc}</div>', unsafe_allow_html=True)
                    
                    st.markdown(f"**數學公式：**")
                    st.code(row['formula_comment'].strip('/ '), language="text")
                    
                    st.markdown("**DolphinDB 程式碼：**")
                    st.code(row['dolphindb_code'], language="python")

if __name__ == "__main__":
    main()
