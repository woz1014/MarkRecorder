import streamlit as st
import pandas as pd
import time

def setDF(list):
    st.session_state.df = pd.DataFrame({
        '設問番号': list,
        'ア': ['' for i in range(len(list))],
        'イ': ['' for i in range(len(list))],
        'ウ': ['' for i in range(len(list))],
        'エ': ['' for i in range(len(list))],
        'オ': ['' for i in range(len(list))],
        'time': [0 for i in range(len(list))]
    })

@st.dialog("確認")
def confirm():
    st.write("このボタンを押すと今まで入力がリセットされます")
    st.write("リセットしても良いですか？")

    if st.button("リセットしてかまいません"):
        st.session_state.time = time.perf_counter()
        setDF(answer_list[st.session_state.year])
        st.rerun()

    if st.button("押し間違えました、リセットしないでください"):
        st.rerun()

# 初期化
answer_list = {
    " ": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25"],
    "令和7年 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11","12","13","14","15","16","17","18","19","20-1","20-2","21","22","23","24"],
    "令和6年 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11","12-1","12-2","13","14","15","16","17","18","19","20","21","22","23","24"],
    "令和5年(再試験) 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11-1","11-2","12","13","14-1","14-2","15","16","17","18","19","20","21","22",""],
    "令和5年 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11","12-1","12-2","13","14","15-1","15-1","16","17","18","19","20","21","22","23"],
    "令和4年 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11","12-1","12-2","13-1","13-2","14","15","16","17","18","19","20","21","22","23"],
    "令和3年 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10-1","10-2","11","12","13","14","15","16","17","18","19","20","21","22-1","22-2","23"],
    "令和2年 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11","12","13","14","15","16","17","18","19","20","21-1","21-2","22","23","24"],
    "令和元年 財務会計": [" 1"," 2"," 3"," 4"," 5"," 6"," 7"," 8"," 9","10","11-1","11-2","12","13","14","15","16","17","18","19","20","21","22-1","22-2","23"],
}

if 'time' not in st.session_state:
    st.session_state.time = time.perf_counter()

if 'year' not in st.session_state:
    st.session_state.year = " "

if 'df' not in st.session_state:
    setDF(answer_list[st.session_state.year])

# サイドバーの表示
with st.sidebar:
    # 年度を選択すると設問番号が変わるしくみ
    ret = st.selectbox(
        "設問番号を以下のものにします",
        options = answer_list.keys()
    )
    # 前回選択したものから変えたら、設問番号を変える
    if st.session_state.year != ret:
        st.session_state.year = ret
        st.session_state.df["設問番号"] = answer_list[st.session_state.year]

    # スライダーで表の高さ設定
    df_height = st.slider("表の高さを変えます", 0, 1000, 650)

    # ボタン表示＆押下時処理
    if st.button("スタート＆リセット"):
        confirm()

# グリッド表示
event = st.dataframe(
    st.session_state.df,
    on_select = "rerun",
    selection_mode = "single-cell",
    hide_index = True,
    height = df_height,
)

# グリッド押下時処理
if event.selection.cells:
    # グリッド押下位置判定
    col = 0
    match event.selection.cells[0][1]:
        case 'ア':
            col += 1
        case 'イ':
            col += 2
        case 'ウ':
            col += 3
        case 'エ':
            col += 4
        case 'オ':
            col += 5

    if col != 0:    # ア～オを押したときのみ反応
        row = event.selection.cells[0][0]

        # 押したセルのみ"〇"
        for i in range(5):
            st.session_state.df.iat[row, i + 1] = ('〇' if i + 1 == col else '')

        # time列に、解答にかかった時間を記録
        prev = st.session_state.time
        st.session_state.time = time.perf_counter()
        st.session_state.df.at[row, 'time'] = st.session_state.df.at[row, 'time'] + st.session_state.time - prev

        # 更新後のデータで再表示
        st.rerun()