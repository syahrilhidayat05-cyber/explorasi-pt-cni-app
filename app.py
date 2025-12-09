import streamlit as st

st.set_page_config(
    page_title="Explorasi PT Ceria Nugraha Indotama",
    page_icon="⛏️",
    layout="centered"
)

# =======================
# JUDUL APLIKASI
# =======================
st.title("⛏️ Explorasi PT Ceria Nugraha Indotama")
st.markdown("---")

ADMIN_PASSWORD = "admin123"

# =======================
# FUNGSI CEK PASSWORD
# =======================
def check_password():
    password = st.text_input("Masukkan Password Admin", type="password")
    if password == ADMIN_PASSWORD:
        return True
    elif password != "":
        st.error("❌ Password salah!")
    return False


# =======================
# TOMBOL: FORM UTAMA
# =======================

st.markdown("### 📋 Form Pengisian Data")

col1, col2 = st.columns(2)

with col1:
    if st.button("📝 Form Daily Report Geologist"):
        st.markdown(
            "[Buka Form](https://docs.google.com/forms/d/e/1FAIpQLSeG8-sWrsJXtBrE7td55fk1dWiuzHYuAL1vPK4XXB8wAnOweA/viewform)",
            unsafe_allow_html=True
        )

with col2:
    if st.button("🧍 Form ABSENSI"):
        st.markdown(
            "[Buka Form](https://docs.google.com/forms/d/1gJ-MmhTCTEDB2y0kYthGTmyIQfQHa6HEj-s3O2DqeBI/preview)",
            unsafe_allow_html=True
        )

st.markdown("")

col3, col4 = st.columns(2)

with col3:
    if st.button("🛠️ Form P2H RIG"):
        st.markdown(
            "[Buka Form](https://form-p2h-cni-exploration.streamlit.app/)",
            unsafe_allow_html=True
        )

with col4:
    st.empty()


# =======================
# DATABASE + FOLDER (PROTECTED)
# =======================

st.markdown("---")
st.markdown("### 🔒 Akses Khusus Admin")

col5, col6 = st.columns(2)

with col5:
    st.markdown("📊 **Database Daily Report Geologist**")
    if check_password():
        if st.button("📊 Buka Database"):
            st.markdown(
                "[Buka Spreadsheet](https://docs.google.com/spreadsheets/d/1Zs8OcxKeTTDMVHkyAQj73Dt74d-C6ILg1EVB5ye_OrU/edit?gid=511236756#gid=511236756)",
                unsafe_allow_html=True
            )

with col6:
    st.markdown("📁 **Folder File Upload**")
    if check_password():
        if st.button("📁 Buka Folder"):
            st.markdown(
                "[Buka Google Drive](https://drive.google.com/drive/folders/1qIlh7Is6mGzOMAjRyoBvPmpSNox1ZqzQvrhWvHHPkx14-bp9LFSQ6oxkeWktBSUOaBwKz7du)",
                unsafe_allow_html=True
            )

st.markdown("---")
st.caption("© 2025 - Explorasi PT Ceria Nugraha Indotama")
