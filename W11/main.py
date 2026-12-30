import streamlit as st
import pandas as pd

# 頁面基本設定
st.set_page_config(page_title="Student Performance Dashboard", page_icon="📊", layout="wide")
st.title("📊 Student Performance Dashboard")
st.caption("學生學習表現儀表板（以下為 12 筆教學用模擬資料）")

# 1. 建立 12 筆模擬學生成績資料
data = {
    "name": ["小安", "小華", "小美", "小傑", "小琳", "小宇", "小晴", "小豪", "小君", "小恩", "小哲", "小涵"],
    "class_name": ["101", "101", "101", "101", "102", "102", "102", "102", "101", "102", "101", "102"],
    "Chinese": [85, 72, 91, 58, 77, 88, 69, 95, 62, 81, 74, 90],
    "English": [78, 55, 93, 66, 82, 71, 59, 88, 73, 96, 64, 84],
    "Math": [92, 48, 76, 65, 83, 57, 94, 72, 61, 89, 54, 80]
}
df = pd.DataFrame(data)

# 2. Sidebar 篩選條件
st.sidebar.header("篩選條件")
class_choice = st.sidebar.selectbox("選擇班級", ["全部", "101", "102"])
subject_choice = st.sidebar.selectbox("選擇分析科目", ["國文", "英文", "數學"])

subject_names = {"國文": "Chinese", "英文": "English", "數學": "Math"}
score_column = subject_names[subject_choice]

if class_choice == "全部":
    filtered_df = df.copy()
else:
    filtered_df = df[df["class_name"] == class_choice].copy()

# 3. 摘要指標卡（含 Challenge 1：及格人數統計）
st.subheader("📌 關鍵指標摘要")
total_students = len(filtered_df)

if total_students > 0:
    average_score = filtered_df[score_column].mean()
    highest_score = filtered_df[score_column].max()
    lowest_score = filtered_df[score_column].min()
    # [Challenge 1] 計算所選科目 60 分以上的及格人數
    pass_count = (filtered_df[score_column] >= 60).sum()
else:
    average_score = highest_score = lowest_score = pass_count = 0

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("學生人數", f"{total_students} 人")
with col2:
    st.metric(f"{subject_choice}平均分數", round(average_score, 1))
with col3:
    st.metric("最高分", highest_score)
with col4:
    st.metric("最低分", lowest_score)
with col5:
    st.metric("及格人數 (≥60分)", f"{pass_count} 人")

st.divider()

# 4. 統計圖表區
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("📊 各科平均分數比較")
    score_columns = ["Chinese", "English", "Math"]
    subject_average = (
        filtered_df[score_columns]
        .mean()
        .rename(index={"Chinese": "國文", "English": "英文", "Math": "數學"})
        .rename_axis("科目")
        .reset_index(name="平均分數")
    )
    st.bar_chart(subject_average, x="科目", y="平均分數")

with chart_col2:
    st.subheader(f"📈 {subject_choice}分數區間分布")
    score_range = pd.cut(
        filtered_df[score_column],
        bins=[-1, 59, 69, 79, 89, 100],
        labels=["未滿60", "60-69", "70-79", "80-89", "90-100"]
    )
    distribution = (
        score_range
        .value_counts(sort=False)
        .rename_axis("分數區間")
        .reset_index(name="人數")
    )
    st.bar_chart(distribution, x="分數區間", y="人數")

st.divider()

# 5. [Challenge 2] 101 班與 102 班平均分數比較（使用原始 df 進行跨班比較）
st.subheader(f"⚖️ 班級比較：101 班 vs 102 班（{subject_choice}）")
class_101 = df[df["class_name"] == "101"]
class_102 = df[df["class_name"] == "102"]

avg_101 = round(class_101[score_column].mean(), 1)
avg_102 = round(class_102[score_column].mean(), 1)

c_col1, c_col2 = st.columns([1, 2])
with c_col1:
    st.metric("101 班平均", avg_101, delta=round(avg_101 - avg_102, 1), help="與 102 班的分數差距")
    st.metric("102 班平均", avg_102, delta=round(avg_102 - avg_101, 1), help="與 101 班的分數差距")

with c_col2:
    class_compare_df = pd.DataFrame({
        "班級": ["101 班", "102 班"],
        "平均分數": [avg_101, avg_102]
    })
    st.bar_chart(class_compare_df, x="班級", y="平均分數")

st.divider()

# 6. 資料明細
st.subheader("📋 學生資料明細")
display_df = filtered_df[["name", "class_name", "Chinese", "English", "Math"]].rename(
    columns={"name": "姓名", "class_name": "班級", "Chinese": "國文", "English": "英文", "Math": "數學"}
)
st.dataframe(display_df, use_container_width=True)
