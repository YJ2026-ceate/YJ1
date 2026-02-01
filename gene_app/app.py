import streamlit as st
import pandas as pd

# === 讀取資料 ===
@st.cache_data
def load_data():
    df = pd.read_excel(
        "578T_Tax660 vs 578T_Parental Different Expression Genes Table.xlsx"
    )
    return df[["Symbol", "log2FoldChange"]].dropna()

df = load_data()

st.title("log2FoldChange Gene Explorer")

# === 第一階段：輸入 Gene ===
gene = st.text_input("請輸入 Gene Symbol（例如 ESR1）")

if gene:
    if gene in df["Symbol"].values:
        gene_fc = df.loc[df["Symbol"] == gene, "log2FoldChange"].values[0]
        st.success(f"{gene} 的 log2FoldChange = {gene_fc:.3f}")
    else:
        st.error("找不到此 Gene")
        st.stop()

    # === 第二階段：輸入條件 ===
    condition = st.text_input("請輸入篩選條件（例如 >1 或 <-0.5）")

    if condition:
        try:
            if condition.startswith(">"):
                value = float(condition[1:])
                result = df[df["log2FoldChange"] > value]
            elif condition.startswith("<"):
                value = float(condition[1:])
                result = df[df["log2FoldChange"] < value]
            else:
                st.error("條件格式錯誤")
                st.stop()

            st.write(f"符合條件的 gene 數量：{len(result)}")
            st.dataframe(result)

            # 下載按鈕
            st.download_button(
                "下載 Excel",
                result.to_excel(index=False),
                file_name="filtered_genes.xlsx"
            )

        except ValueError:
            st.error("數值格式錯誤")
