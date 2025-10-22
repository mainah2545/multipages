import streamlit as st

st.set_page_config(
    page_title="ผลงาน",
    page_icon="📁",
)

st.title("ผลงานและโปรเจค 📁")

st.subheader("โปรเจคที่ 1: ระบบแนะนำสินค้า (E-commerce Recommendation)")
st.write("""
- **เทคโนโลยี:** Python, Pandas, Scikit-learn
- **รายละเอียด:** พัฒนาระบบแนะนำสินค้าโดยใช้ Collaborative Filtering เพื่อเพิ่มยอดขาย
""")

st.subheader("โปรเจคที่ 2: Dashboard วิเคราะห์ข้อมูลการขาย")
st.write("""
- **เทคโนโลยี:** Streamlit, Plotly, Pandas
- **รายละเอียด:** สร้าง Dashboard แบบ Interactive เพื่อให้ทีม Marketing ใช้วิเคราะห์ข้อมูล
""")

st.subheader("โปรเจคที่ 3: Web Scraping ข้อมูล")
st.write("""
- **เทคโนโลยี:** BeautifulSoup, Scrapy
- **รายละเอียด:** ดึงข้อมูลราคาสินค้าจากเว็บคู่แข่งเพื่อนำมาวิเคราะห์
""")