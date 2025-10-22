import streamlit as st

st.set_page_config(
    page_title="หน้าหลัก | แนะนำตัว",
    page_icon="👋",
    layout="wide"
)

st.title("ยินดีต้อนรับสู่โปรเจคแนะนำตัว 🚀")
st.sidebar.success("เลือกหน้าต่างๆ ด้านบนเพื่อดูข้อมูล")

st.write("สวัสดีค่ะ นี่คือโปรเจค Multipages App ด้วย Streamlit")
st.write("---")

user_name = st.text_input(
    "กรุณาป้อนชื่อของคุณ:"
)

st.markdown("""
### เกี่ยวกับโปรเจคนี้
โปรเจคนี้สาธิตวิธีการสร้างแอปพลิเคชันแบบ Multipages โดยใช้ Streamlit 
รวมถึงวิธีการส่งข้อมูลระหว่างหน้าต่างๆ โดยใช้ `st.session_state`
""")