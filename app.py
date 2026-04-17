import streamlit as st
import random

def generate_wasazan():
    # 答えが整数になるよう、(和 + 差) が偶数になる組み合わせを生成
    diff = random.randint(2, 20)
    # 和を、差と同じ偶奇にする
    total = random.randint(diff + 10, 100)
    if (total + diff) % 2 != 0:
        total += 1
        
    larger = (total + diff) // 2
    smaller = total - larger
    
    question = f"A君とB君が持っているカードの合計は{total}枚で、A君の方がB君より{diff}枚多いです。A君は何枚持っていますか？"
    answer = f"式：({total} + {diff}) ÷ 2 = {larger}\n答え：{larger}枚"
    
    return question, answer

st.title("Geeky.a.Dadの算数数値替えツール")
if st.button("和差算の問題を生成"):
    q, a = generate_wasazan()
    st.subheader("【問題】")
    st.write(q)
    with st.expander("答えを見る"):
        st.write(a)
