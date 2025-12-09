import streamlit as st

# =======================
# KONFIGURASI HALAMAN
# =======================
st.set_page_config(
    page_title="Explorasi PT Ceria Nugraha Indotama",
    page_icon="⛏️",
    layout="centered"
)

# =======================
# JUDUL
# =======================
st.title("⛏️ Explorasi PT Ceria Nugraha Indotama")
st.markdown("---")

# =======================
# FORM BUTTONS
# =======================

st.subheader("📋 Form Pengisian Data")

col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "📝 Form Daily Report Geologist",
        "https://docs.google.com/forms/d/e/1FAIpQLSeG8-sWrsJXtBrE7td55fk1dWiuzHYuAL1vPK4XXB8wAnOweA/viewform",
        use_container_width=True
    )

with col2:
    st.link_button(
        "🧍 Form ABSENSI",
        "https://docs.google.com/forms/d/1gJ-MmhTCTEDB2y0kYthGTmyIQfQHa6HEj-s3O2DqeBI/preview",
        use_container_width=True
    )

col3, col4 = st.columns(2)

with col3:
    st.link_button(
        "🛠️ Form P2H RIG",
        "https://form-p2h-cni-exploration.streamlit.app/",
        use_container_width=True
    )

with col4:
    st.empty()

# =======================
# ADMIN LOGIN
# =======================

st.markdown("---")
st.subheader("🔒 Akses Khusus Admin")

ADMIN_PASSWORD = "admin123"

if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

password = st.text_input("Masukkan Password Admin", type="password", key="admin_pass")

if password == ADMIN_PASSWORD:
    st.session_state.is_admin = True
elif password != "":
    st.error("❌ Password salah!")

# =======================
# ADMIN BUTTONS
# =======================

col5, col6 = st.columns(2)

with col5:
    if st.session_state.is_admin:
        st.link_button(
            "📊 Database Daily Report Geologist",
            "https://docs.google.com/spreadsheets/d/1Zs8OcxKeTTDMVHkyAQj73Dt74d-C6ILg1EVB5ye_OrU/edit?gid=511236756#gid=511236756",
            use_container_width=True
        )
    else:
        st.button("📊 Database Daily Report Geologist (Admin Only)", disabled=True)

with col6:
    if st.session_state.is_admin:
        st.link_button(
            "📁 Folder File Upload",
            "https://drive.google.com/drive/folders/1qIlh7Is6mGzOMAjRyoBvPmpSNox1ZqzQvrhWvHHPkx14-bp9LFSQ6oxkeWktBSUOaBwKz7du",
            use_container_width=True
        )
    else:
        st.button("📁 Folder File Upload (Admin Only)", disabled=True)

# =======================
# FOOTER
# =======================

st.markdown("---")
st.caption("© 2025 - Explorasi PT Ceria Nugraha Indotama")
