import streamlit as st
import pandas as pd

# ------------------------------
# 1. 網頁基本設定
# ------------------------------
st.set_page_config(page_title="Student Learning Insight", page_icon="📘", layout="wide")
# ------------------------------
# 2. 建立模擬成績資料
# ------------------------------
data = {
    "name": [
        "小安",
        "小華",
        "小美",
        "小傑",
        "小琳",
        "小宇",
        "小晴",
        "小豪",
        "小君",
        "小恩",
        "小哲",
        "小涵",
    ],
    "class_name": [
        "101",
        "101",
        "101",
        "101",
        "102",
        "102",
        "102",
        "102",
        "101",
        "102",
        "101",
        "102",
    ],
    "Chinese": [85, 72, 91, 58, 77, 88, 69, 95, 62, 81, 74, 90],
    "English": [78, 55, 93, 66, 82, 71, 59, 88, 73, 96, 64, 84],
    "Math": [92, 48, 76, 65, 83, 57, 94, 72, 61, 89, 54, 80],
}
df = pd.DataFrame(data)
# ------------------------------
# 3. App 標題與功能導覽
# ------------------------------
st.title("Student Learning Insight")
st.caption("學生學習表現查詢原型｜教學用模擬資料")
page = st.sidebar.radio("功能選單", ["學習概況", "個別學生查詢", "使用說明"])

# ------------------------------
# 4. 功能一：學習概況
# ------------------------------
if page == "學習概況":
    st.header("學習概況")
    st.write("快速了解目前模擬資料的整體表現。")
    total_students = len(df)
    chinese_avg = df["Chinese"].mean()
    english_avg = df["English"].mean()
    math_avg = df["Math"].mean()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("學生人數", total_students)
    with col2:
        st.metric("班級數", df["class_name"].nunique())
    with col3:
        st.metric("資料筆數", len(df))
    st.subheader("各科平均分數")
    subject_average = pd.DataFrame(
        {
            "科目": ["國文", "英文", "數學"],
            "平均分數": [chinese_avg, english_avg, math_avg],
        }
    )
    st.bar_chart(subject_average, x="科目", y="平均分數")
    st.info("以上數據為教學用模擬資料。")

# ------------------------------
# 5. 功能二：個別學生查詢
# ------------------------------
elif page == "個別學生查詢":
    st.header("個別學生查詢")
    st.write("選擇學生後，查看個別學習表現。")

    # --- Challenge 2：科目對應字典 ---
    subject_names = {"國文": "Chinese", "英文": "English", "數學": "Math"}

    with st.form("student_search_form"):
        student_name = st.selectbox("請選擇學生", df["name"].tolist())
        # --- Challenge 2：新增科目選擇下拉選單 ---
        selected_subject = st.selectbox("請選擇科目", ["國文", "英文", "數學"])
        submitted = st.form_submit_button("查詢學生")

    if submitted:
        result = df[df["name"] == student_name]
        if not result.empty:
            student = result.iloc[0]
            average = result[["Chinese", "English", "Math"]].mean(axis=1).iloc[0]
            st.success("查詢完成！")
            st.subheader(f"{student_name} 的學習資料")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("班級", student["class_name"])
            with col2:
                st.metric("三科平均分數", round(average, 1))

            # --- Challenge 1：增加學生學習摘要 ---
            if average >= 80:
                st.success("三科平均達 80 分以上")
            else:
                st.info("可進一步查看各科成績")

            # --- Challenge 2：顯示所選科目成績與及格判斷 ---
            st.subheader(f"單科查詢：{selected_subject}")
            col_name = subject_names[selected_subject]
            subject_score = student[col_name]
            st.write(f"**{selected_subject}成績**：{subject_score} 分")
            if subject_score >= 60:
                st.success("是否達到 60 分：是（及格）")
            else:
                st.warning("是否達到 60 分：否（未滿 60 分）")

            score_result = pd.DataFrame(
                {
                    "科目": ["國文", "英文", "數學"],
                    "成績": [student["Chinese"], student["English"], student["Math"]],
                }
            )
            st.bar_chart(score_result, x="科目", y="成績")
            st.dataframe(score_result, use_container_width=True)
        else:
            st.warning("找不到這位學生的資料。")

# ------------------------------
# 6. 功能三：使用說明
# ------------------------------
else:
    st.header("使用說明")
    st.write("本 App 提供三項基本功能：")
    st.markdown("""
1. **學習概況**：查看整體學生人數與各科平均分數。
2. **個別學生查詢**：選擇學生，查看個別成績。
3. **使用說明**：了解本 App 的功能與資料來源。
    """)
    st.subheader("資料欄位")
    st.write("name：學生姓名")
    st.write("class_name：班級")
    st.write("Chinese：國文成績")
    st.write("English：英文成績")
    st.write("Math：數學成績")

    st.info("本作品使用 12 筆教學用模擬資料，並非真實學生資料。")

    st.subheader("操作方式")
    st.write("1. 從左側功能選單選擇功能。")
    st.write("2. 進入個別學生查詢。")
    st.write("3. 選擇學生姓名。")
    st.write("4. 按下查詢學生。")
    st.write("5. 查看查詢結果。")
