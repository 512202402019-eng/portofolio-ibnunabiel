import streamlit as st
import os

# ============================================
# KONFIGURASI HALAMAN
# ============================================
st.set_page_config(
    page_title="Portofolio | Ibnu Nabiel",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================
# DATA PRIBADI
# ============================================
PROFILE = {
    "name": "Ibnu Nabiel",
    "title": "Developer & 3D Design Software",
    "tagline": "Mahasiswa Teknik Industri yang suka ngoding dan desain 3D",
    "email": "ibnunabielardiansyah@gmail.com", 
    "phone": "083817977083",      
    "location": "Semarang, Indonesia",
    "bio": (
        "Saya mahasiswa Teknik Industri semester 4 di UDINUS. Saya tertarik dengan dunia development "
        "dan desain 3D. Selama kuliah, saya belajar membuat aplikasi sederhana dan mendesain model 3D "
        "untuk berbagai keperluan. Terakhir, saya sedang mendalami Machine Learning lewat IBM di Coursera."
    ),
}

SKILLS = {
    "Development": ["Python", "Web Development", "JavaScript", "Database", "Streamlit", "Machine Learning"],
    "3D Design & CAD": ["Blender", "Fusion 360", "SolidWorks", "3D Rendering", "Technical Drawing"],
    "Engineering & Tools": ["AutoCAD", "Ergonomi", "Sistem Manufaktur", "Figma", "Adobe Photoshop"],
}

EXPERIENCE = [
    {
        "role": "Freelance 3D Designer & Developer",
        "company": "Proyek Pribadi",
        "period": "2023 — Sekarang",
        "description": "Mengerjakan proyek desain 3D, rendering produk, dan pembuatan aplikasi web sederhana.",
    },
    {
        "role": "Asisten Praktikum / Staff Lab",
        "company": "Universitas Dian Nuswantoro",
        "period": "2024 — 2024",
        "description": "Membantu mahasiswa lain dalam praktikum desain 3D dan pemrograman dasar di lab kampus.",
    },
]

EDUCATION = [
    {
        "degree": "S1 Teknik Industri (Semester 4)",
        "school": "Universitas Dian Nuswantoro (UDINUS)",
        "period": "2023 — Sekarang",
        "description": "Saat ini sedang menempuh pendidikan semester 4. Belajar tentang sistem manufaktur, ergonomi, dan integrasi teknologi dalam industri.",
    },
]

PROJECTS = [
    {
        "title": "3D CAD Truck Design (Tugas UDINUS)", 
        "description": "Desain dan perakitan model 3D Truck menggunakan software CAD. Proyek ini mencakup perhitungan volume material (ABS Plastic & Steel) dan pembuatan Parts List lengkap.", 
        "tech": ["Fusion 360", "SolidWorks", "3D Modeling"], 
        "icon": "🚚",
        "pdf": "Truck_Ibnu.pdf" # Nama file PDF Anda
    },
    {
        "title": "Website skinheare.lovestoblog.com", 
        "description": "Proyek pengembangan web. Membangun dan mengelola domain serta tampilan website menggunakan platform web modern.", 
        "tech": ["Web Development", "Hosting", "UI/UX"], 
        "icon": "🌐",
        "link": "https://skinheare.lovestoblog.com"
    },
    {
        "title": "Industrial Dashboard App", 
        "description": "Aplikasi web sederhana untuk memantau data produksi pabrik secara real-time.", 
        "tech": ["Python", "Streamlit"], 
        "icon": "📈"
    },
]

CERTIFICATES = [
    {"title": "Coursera IBM Machine Learning", "file": "sertifikat1.jpg"},
    {"title": "3D Design Fundamentals", "file": "sertifikat2.jpg"},
    {"title": "Web Development Basics", "file": "sertifikat3.jpg"},
]

TOOLS = [
    ("💻", "VS Code", "Code Editor"), 
    ("🧊", "Blender", "3D Modeling"), 
    ("⚙️", "Fusion 360", "3D CAD Design"),
    ("🐙", "Git & GitHub", "Version control"), 
    ("🎨", "Figma", "UI/UX Design"), 
    ("🛠️", "SolidWorks", "3D CAD"),
]

# ============================================
# CUSTOM CSS (Tampilan Dark Modern)
# ============================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Playfair+Display:wght@400;600;700;900&display=swap');
:root {
    --bg: #0a0e1a; --bg-card: #131826; --bg-hover: #1a2030;
    --accent: #64ffda; --accent-2: #bd34fe; --text: #e6f1ff;
    --text-muted: #8892b0; --border: rgba(100, 255, 218, 0.15);
}
.stApp {background: linear-gradient(180deg, #0a0e1a 0%, #0d1220 50%, #0a0e1a 100%); color: var(--text);}
    .block-container {padding: 2rem 1rem !important; max-width: 100% !important;}
    section[data-testid="stSidebar"] {width: 240px !important;}
#MainMenu, footer, header {visibility: hidden;}
* {font-family: 'Inter', sans-serif !important;}
h1, h2, h3 {color: var(--text) !important;}
.hero-section {text-align: center; padding: 4rem 1rem 2rem;}
.hero-greeting {font-size: 1.1rem; color: var(--accent); font-weight: 500; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 1rem;}
.hero-name {font-family: 'Playfair Display', serif !important; font-size: 4.5rem; font-weight: 900; background: linear-gradient(135deg, #64ffda 0%, #bd34fe 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; line-height: 1.1; margin: 0;}
.hero-title {font-size: 1.6rem; color: var(--text-muted); font-weight: 300; margin-top: 1rem;}
.hero-desc {font-size: 1.05rem; color: var(--text-muted); max-width: 600px; margin: 1.5rem auto; line-height: 1.7;}
.section-header {display: flex; align-items: baseline; gap: 1rem; margin: 3rem 0 2rem;}
.section-num {color: var(--accent); font-family: 'Playfair Display', serif !important; font-size: 1.5rem; font-weight: 600;}
.section-title {font-family: 'Playfair Display', serif !important; font-size: 2.2rem; font-weight: 700; color: var(--text); white-space: nowrap;}
.section-line {flex: 1; height: 1px; background: linear-gradient(90deg, var(--border) 0%, transparent 100%);}
.card {background: var(--bg-card); border: 1px solid var(--border); border-radius: 16px; padding: 1.8rem; transition: all 0.3s ease; height: 100%;}
.card:hover {border-color: var(--accent); background: var(--bg-hover); transform: translateY(-4px); box-shadow: 0 12px 40px rgba(100, 255, 218, 0.08);}
.project-icon {font-size: 3rem; margin-bottom: 1rem;}
.project-title {font-size: 1.3rem; font-weight: 700; color: var(--text); margin-bottom: 0.5rem;}
.project-desc {font-size: 0.95rem; color: var(--text-muted); line-height: 1.6; margin-bottom: 1rem;}
.tech-badge {display: inline-block; background: rgba(100, 255, 218, 0.08); color: var(--accent); padding: 0.3rem 0.8rem; border-radius: 20px; font-size: 0.8rem; margin: 0.2rem 0.2rem 0.2rem 0; border: 1px solid var(--border); font-weight: 500;}
.skill-cat {color: var(--accent); font-size: 1.1rem; font-weight: 600; margin-bottom: 0.8rem;}
.timeline {position: relative; padding-left: 0.5rem;}
.timeline-item {position: relative; padding-bottom: 2rem; padding-left: 1.8rem; border-left: 2px solid var(--border);}
.timeline-item:last-child {border-left: 2px solid transparent; padding-bottom: 0;}
.timeline-item::before {content: ''; position: absolute; left: -7px; top: 0.3rem; width: 12px; height: 12px; background: var(--accent); border-radius: 50%; box-shadow: 0 0 12px rgba(100, 255, 218, 0.5);}
.timeline-role {font-size: 1.2rem; font-weight: 700; color: var(--text);}
.timeline-company {color: var(--accent); font-size: 0.95rem; font-weight: 500;}
.timeline-period {color: var(--text-muted); font-size: 0.85rem; font-style: italic;}
.timeline-desc {color: var(--text-muted); font-size: 0.95rem; margin-top: 0.5rem; line-height: 1.6;}
.stButton > button {background: transparent; border: 1.5px solid var(--accent); color: var(--accent); border-radius: 8px; padding: 0.5rem 1.5rem; font-weight: 500; transition: all 0.3s; width: 100%;}
.stButton > button:hover {background: rgba(100, 255, 218, 0.1); border-color: var(--accent); color: var(--accent);}
section[data-testid="stSidebar"] {background: var(--bg-card); border-right: 1px solid var(--border);}
section[data-testid="stSidebar"] .stRadio > label {color: var(--text);}
section[data-testid="stSidebar"] a {color: var(--accent); text-decoration: none;}
.contact-item {display: flex; align-items: center; gap: 0.8rem; padding: 1rem; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; margin-bottom: 0.8rem; transition: all 0.3s;}
.contact-item:hover {border-color: var(--accent); background: var(--bg-hover);}
.contact-icon {font-size: 1.5rem;}
.contact-label {color: var(--text-muted); font-size: 0.8rem;}
.contact-value {color: var(--text); font-weight: 500;}
.stat-box {text-align: center; padding: 1.5rem; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px;}
.stat-number {font-family: 'Playfair Display', serif !important; font-size: 2.5rem; font-weight: 700; background: linear-gradient(135deg, #64ffda 0%, #bd34fe 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;}
.stat-label {color: var(--text-muted); font-size: 0.9rem; margin-top: 0.3rem;}
hr {border-color: var(--border) !important;}
.stTextInput > div > div > input, .stTextArea > div > div > textarea {background: var(--bg-card) !important; border: 1px solid var(--border) !important; color: var(--text) !important; border-radius: 8px !important;}
</style>
""", unsafe_allow_html=True)

# ============================================
# NAVIGASI
# ============================================
PAGES = ["🏠 Beranda", "👤 Tentang", "🛠️ Keahlian", "💼 Pengalaman", "🎯 Proyek", "📜 Sertifikat", "📞 Kontak"]

if "current_page" not in st.session_state:
    st.session_state.current_page = PAGES[0]

with st.sidebar:
    st.markdown("### ✨ Portofolio Ibnu")
    st.markdown("---")
    selected = st.radio("📍 Navigasi", PAGES, index=PAGES.index(st.session_state.current_page), label_visibility="collapsed")
    st.session_state.current_page = selected
    st.markdown("---")
    st.markdown("#### 📫 Terhubung")
    st.markdown(f"[📧 Email](mailto:{PROFILE['email']})  \n[💼 LinkedIn](https://linkedin.com)  \n[🐙 GitHub](https://github.com)")
    st.markdown("---")
    st.caption("© 2025 Ibnu Nabiel. Dibuat dengan Streamlit.")

page = st.session_state.current_page

# ============================================
# HALAMAN: BERANDA
# ============================================
if page == "🏠 Beranda":
    st.markdown(f"""
    <div class="hero-section">
        <div class="hero-greeting">👋 Halo, Selamat Datang</div>
        <h1 class="hero-name">{PROFILE['name']}</h1>
        <div class="hero-title">{PROFILE['title']}</div>
        <p class="hero-desc">{PROFILE['tagline']}.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1: st.markdown('<div class="stat-box"><div class="stat-number">3D</div><div class="stat-label">Design Specialist</div></div>', unsafe_allow_html=True)
    with col2: st.markdown('<div class="stat-box"><div class="stat-number">Dev</div><div class="stat-label">App Builder</div></div>', unsafe_allow_html=True)
    with col3: st.markdown('<div class="stat-box"><div class="stat-number">TI</div><div class="stat-label">Industri UDINUS</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='text-align:center; margin:2rem 0;'>", unsafe_allow_html=True)
    col_a, col_b, col_c = st.columns([2, 1, 2])
    with col_b:
        if st.button("📜 Lihat Sertifikat"):
            st.session_state.current_page = "📜 Sertifikat"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# ============================================
# HALAMAN: TENTANG
# ============================================
elif page == "👤 Tentang":
    st.markdown("""
    <div class="section-header">
        <span class="section-num">01.</span>
        <span class="section-title">Tentang Saya</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([2, 3])

    with col1:
        if os.path.exists("profile.jpg"):
            st.image("profile.jpg", width=250)
        else:
            st.markdown("""
            <div style="text-align:center; padding:2rem; background:var(--bg-card); border:1px solid var(--border); border-radius:16px;">
                <div style="font-size:6rem;">👨‍💻</div>
                <h3 style="margin-top:1rem;">Ibnu Nabiel</h3>
                <p style="color:var(--accent); font-weight:500;">Developer & 3D Designer</p>
                <p style="color:var(--text-muted); font-size:0.9rem;">📍 Semarang, Indonesia</p>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <p style="font-size:1.1rem; line-height:1.8; color:var(--text-muted);">{PROFILE['bio']}</p>
        <p style="font-size:1.05rem; line-height:1.8; color:var(--text-muted);">
            Selain coding, saya suka belajar software 3D terbaru dan eksplorasi rendering.
        </p>
        """, unsafe_allow_html=True)

# ============================================
# HALAMAN: KEAHLIAN
# ============================================
elif page == "🛠️ Keahlian":
    st.markdown("""
    <div class="section-header">
        <span class="section-num">01.</span>
        <span class="section-title">Keahlian & Teknologi</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    for category, skills in SKILLS.items():
        st.markdown(f"""
        <div style="margin-bottom:1.5rem;">
            <div class="skill-cat">{category}</div>
            {''.join(f'<span class="tech-badge">{s}</span>' for s in skills)}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-header" style="margin-top:3rem;">
        <span class="section-num">02.</span>
        <span class="section-title">Tools & Workflow</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    for i, (icon, name, desc) in enumerate(TOOLS):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="card" style="display:flex; align-items:center; gap:1rem; padding:1.2rem; margin-bottom:1rem;">
                <div style="font-size:2rem;">{icon}</div>
                <div>
                    <div style="font-weight:600; color:var(--text);">{name}</div>
                    <div style="color:var(--text-muted); font-size:0.85rem;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ============================================
# HALAMAN: PENGALAMAN
# ============================================
elif page == "💼 Pengalaman":
    st.markdown("""
    <div class="section-header">
        <span class="section-num">01.</span>
        <span class="section-title">Pengalaman Kerja</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="timeline">', unsafe_allow_html=True)
    for exp in EXPERIENCE:
        st.markdown(f"""
        <div class="timeline-item">
            <div class="timeline-role">{exp['role']}</div>
            <div class="timeline-company">{exp['company']}</div>
            <div class="timeline-period">{exp['period']}</div>
            <div class="timeline-desc">{exp['description']}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="section-header" style="margin-top:3rem;">
        <span class="section-num">02.</span>
        <span class="section-title">Pendidikan</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="timeline">', unsafe_allow_html=True)
    for edu in EDUCATION:
        st.markdown(f"""
        <div class="timeline-item">
            <div class="timeline-role">{edu['degree']}</div>
            <div class="timeline-company">{edu['school']}</div>
            <div class="timeline-period">{edu['period']}</div>
            <div class="timeline-desc">{edu['description']}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ============================================
# HALAMAN: PROYEK (DENGAN PDF & LINK)
# ============================================
elif page == "🎯 Proyek":
    st.markdown("""
    <div class="section-header">
        <span class="section-num">01.</span>
        <span class="section-title">Proyek Pilihan</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(2)
    for i, project in enumerate(PROJECTS):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="card" style="margin-bottom:1.5rem;">
                <div style="display:flex; align-items:start; justify-content:space-between;">
                    <div class="project-icon">{project['icon']}</div>
                    <div style="color:var(--accent); font-size:1.5rem;">↗</div>
                </div>
                <div class="project-title">{project['title']}</div>
                <div class="project-desc">{project['description']}</div>
                <div style="margin-top:0.5rem; margin-bottom:1rem;">
                    {''.join(f'<span class="tech-badge">{t}</span>' for t in project['tech'])}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Logika untuk menampilkan tombol Download PDF
            if "pdf" in project:
                if os.path.exists(project["pdf"]):
                    with open(project["pdf"], "rb") as pdf_file:
                        PDFbyte = pdf_file.read()
                    st.download_button(
                        label="📥 Download Laporan PDF",
                        data=PDFbyte,
                        file_name=project["pdf"],
                        mime='application/octet-stream'
                    )
                else:
                    st.warning(f"File {project['pdf']} belum dimasukkan ke folder.")
            
            # Logika untuk menampilkan tombol Kunjungi Website
            if "link" in project:
                st.markdown(f"[🌐 Kunjungi Website]({project['link']})")

# ============================================
# HALAMAN: SERTIFIKAT
# ============================================
elif page == "📜 Sertifikat":
    st.markdown("""
    <div class="section-header">
        <span class="section-num">01.</span>
        <span class="section-title">Sertifikat</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    for i, cert in enumerate(CERTIFICATES):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="card" style="text-align:center; margin-bottom:1.5rem;">
                <h3 style="font-size:1.2rem; color:var(--text);">{cert['title']}</h3>
            </div>
            """, unsafe_allow_html=True)
            
            if os.path.exists(cert["file"]):
                st.image(cert["file"], use_container_width=True)
            else:
                st.warning(f"File {cert['file']} tidak ditemukan.")

# ============================================
# HALAMAN: KONTAK
# ============================================
elif page == "📞 Kontak":
    st.markdown("""
    <div class="section-header">
        <span class="section-num">01.</span>
        <span class="section-title">Hubungi Saya</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        contacts = [
            ("📧", "Email", PROFILE["email"]),
            ("📱", "Phone", PROFILE["phone"]),
            ("📍", "Lokasi", PROFILE["location"]),
            ("💼", "LinkedIn", "linkedin.com/in/ibnunabiel"),
            ("🐙", "GitHub", "github.com/ibnunabiel"),
        ]
        for icon, label, value in contacts:
            st.markdown(f"""
            <div class="contact-item">
                <div class="contact-icon">{icon}</div>
                <div>
                    <div class="contact-label">{label}</div>
                    <div class="contact-value">{value}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 📨 Kirim Pesan")
        with st.form("contact_form"):
            name = st.text_input("Nama", placeholder="Nama Anda")
            email = st.text_input("Email", placeholder="email@anda.com")
            message = st.text_area("Pesan", placeholder="Tulis pesan Anda di sini...", height=120)
            submitted = st.form_submit_button("🚀 Kirim Pesan")
            if submitted:
                if name and email and message:
                    st.success(f"✅ Terima kasih {name}! Pesan Anda telah dikirim.")
                else:
                    st.error("⚠️ Mohon isi minimal Nama, Email, dan Pesan.")
