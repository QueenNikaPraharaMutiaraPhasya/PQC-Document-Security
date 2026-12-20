import streamlit as st

from crypto_service import (
    generate_keypair,
    sign_document,
    verify_document,
    get_fingerprint,
)

st.set_page_config(page_title="PQC Document Security", page_icon="🔐", layout="wide")

# ----------------------------------------------------------------------------
# Session state
# ----------------------------------------------------------------------------
PAGES = ["Home", "Penjelasan", "How It Works", "Workspace"]
for key, default in {
    "public_key": None,
    "private_key": None,
    "nav": "Home",
    "card": 0,
    "flipped": False,
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


def go(page):
    st.session_state.nav = page


def card_move(delta):
    st.session_state.card = max(0, min(3, st.session_state.card + delta))
    st.session_state.flipped = False


def card_flip():
    st.session_state.flipped = not st.session_state.flipped


def html(s):
    # strip indentation so Markdown never treats the HTML as a code block
    st.markdown("".join(l.strip() for l in s.splitlines()), unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# Mascot (inline SVG, 4 poses)
# ----------------------------------------------------------------------------
def mascot(pose="welcome", size=260):
    arm = "#4b3fc4"
    eyes = (
        '<circle cx="82" cy="68" r="8" fill="#19D9E8"/><circle cx="118" cy="68" r="8" fill="#19D9E8"/>'
    )
    if pose == "success":
        eyes = (
            '<path d="M72 72 Q82 58 92 72" stroke="#19D9E8" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<path d="M108 72 Q118 58 128 72" stroke="#19D9E8" stroke-width="5" fill="none" stroke-linecap="round"/>'
        )
    elif pose == "thinking":
        eyes = (
            '<circle cx="82" cy="68" r="8" fill="#19D9E8"/><circle cx="118" cy="70" r="5" fill="#19D9E8"/>'
        )
    arms = {
        "welcome": f'<path d="M62 140 L38 168" /><path d="M138 140 L170 100" />'
        f'<circle cx="172" cy="96" r="9" fill="{arm}" stroke="none"/>',
        "thinking": '<path d="M62 140 L38 168" /><path d="M138 142 L118 112" />'
        f'<circle cx="116" cy="108" r="9" fill="{arm}" stroke="none"/>',
        "security": '<path d="M62 140 L40 172" /><path d="M138 140 L160 172" />',
        "success": f'<path d="M62 140 L34 104" /><path d="M138 140 L166 104" />'
        f'<circle cx="32" cy="100" r="9" fill="{arm}" stroke="none"/>'
        f'<circle cx="168" cy="100" r="9" fill="{arm}" stroke="none"/>',
    }[pose]
    symbol = {
        "success": '<path d="M82 160 L96 174 L120 146" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        "security": '<rect x="86" y="156" width="28" height="22" rx="5" fill="#fff"/>'
        '<path d="M91 156 V148 a9 9 0 0 1 18 0 V156" stroke="#fff" stroke-width="5" fill="none"/>',
    }.get(
        pose,
        '<path d="M100 138 V198 Q64 184 64 166 V144 Z" fill="#fff" opacity=".9"/>'
        '<path d="M100 138 V198 Q136 184 136 166 V144 Z" fill="#fff" opacity=".35"/>',
    )
    bubble = ""
    if pose == "thinking":
        bubble = '<circle cx="160" cy="40" r="4" fill="#9065F5"/><circle cx="172" cy="28" r="6" fill="#9065F5"/><circle cx="188" cy="12" r="9" fill="#9065F5"/>'
    return (
        f'<svg viewBox="0 0 210 220" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Maskot PQC">'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#19D9E8"/><stop offset=".5" stop-color="#1677FF"/><stop offset="1" stop-color="#9065F5"/>'
        '</linearGradient></defs>'
        '<ellipse cx="100" cy="214" rx="46" ry="5" fill="#19D9E8" opacity=".18"/>'
        '<line x1="100" y1="20" x2="100" y2="8" stroke="#19D9E8" stroke-width="4"/><circle cx="100" cy="6" r="5" fill="#19D9E8"/>'
        '<rect x="26" y="48" width="14" height="40" rx="7" fill="#9065F5"/><rect x="160" y="48" width="14" height="40" rx="7" fill="#9065F5"/>'
        '<rect x="40" y="20" width="120" height="94" rx="40" fill="#1a2347" stroke="url(#g)" stroke-width="4"/>'
        '<rect x="55" y="45" width="90" height="46" rx="23" fill="#0a1020"/>'
        f'{eyes}'
        f'<g stroke="{arm}" stroke-width="13" stroke-linecap="round" fill="none">{arms}</g>'
        '<path d="M56 124 H144 V168 Q144 198 100 214 Q56 198 56 168 Z" fill="url(#g)" stroke="#0a1020" stroke-width="3"/>'
        f'{symbol}{bubble}</svg>'
    )


# ----------------------------------------------------------------------------
# CSS
# ----------------------------------------------------------------------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap');
:root{--bg:#080D1B;--bg2:#10172A;--card:#131C31;--blue:#1677FF;--cyan:#19D9E8;--purple:#9065F5;--text:#F5F7FF;--muted:#A6B1C7;--border:#27334D;
--grad:linear-gradient(90deg,#19D9E8,#1677FF 55%,#9065F5);}
html,body,[data-testid="stAppViewContainer"],.stApp{background:radial-gradient(900px 500px at 85% -5%,rgba(144,101,245,.22),transparent 60%),radial-gradient(800px 500px at 0% 10%,rgba(22,119,255,.18),transparent 60%),var(--bg)!important;color:var(--text);font-family:'Inter',sans-serif;}
[data-testid="stHeader"],footer,#MainMenu{display:none!important;}
.block-container{max-width:1180px;padding:1.2rem 1.5rem 4rem;}
h1,h2,h3,h4{font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.02em;color:var(--text);}
p,li,label,span,div{font-family:'Inter',sans-serif;}
.stApp p,.stApp li{color:var(--muted);}
.grad{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent!important;}
.brand{font-family:'Space Grotesk';font-weight:700;font-size:1.25rem;color:var(--text);display:flex;align-items:center;gap:.6rem;}
.brand i{width:14px;height:14px;border-radius:5px;background:var(--grad);display:inline-block;box-shadow:0 0 14px rgba(25,217,232,.6);}
/* nav */
div[role="radiogroup"]{gap:.3rem;flex-wrap:wrap;}
div[role="radiogroup"] label{background:transparent;border:1px solid transparent;border-radius:999px;padding:.35rem 1rem;cursor:pointer;transition:all .2s;}
div[role="radiogroup"] label>div:first-child{display:none;}
div[role="radiogroup"] label p{color:var(--muted)!important;font-weight:500;font-size:.92rem;}
div[role="radiogroup"] label:hover{border-color:var(--border);}
div[role="radiogroup"] label:has(input:checked){background:var(--bg2);border-color:var(--cyan);box-shadow:0 0 16px rgba(25,217,232,.25);}
div[role="radiogroup"] label:has(input:checked) p{color:var(--text)!important;}
/* hero */
.chip{display:inline-block;border:1px solid var(--border);background:rgba(19,28,49,.7);color:var(--cyan);font-family:'JetBrains Mono';font-size:.75rem;padding:.3rem .8rem;border-radius:999px;margin-bottom:1.2rem;}
.hero h1{font-size:clamp(2.2rem,5vw,3.9rem);line-height:1.05;font-weight:700;margin:0 0 1rem;}
.hero p{font-size:1.08rem;max-width:34rem;line-height:1.65;}
.hero-art{display:flex;justify-content:center;align-items:center;padding:1rem;border-radius:28px;border:1px solid var(--border);background:linear-gradient(160deg,rgba(144,101,245,.18),rgba(22,119,255,.08) 60%,rgba(25,217,232,.1));box-shadow:0 0 60px rgba(22,119,255,.18);}
.hero-art svg{animation:float 5s ease-in-out infinite;}
@keyframes float{50%{transform:translateY(-8px);}}
/* cards */
.card{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:1.4rem;height:100%;transition:transform .2s,border-color .2s,box-shadow .2s;}
.card:hover{transform:translateY(-3px);border-color:var(--cyan);box-shadow:0 10px 30px rgba(22,119,255,.18);}
.card h4{margin:.2rem 0 .4rem;font-size:1.1rem;}
.card p{margin:0;font-size:.92rem;line-height:1.55;}
.ico{width:42px;height:42px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--bg2);border:1px solid var(--border);font-family:'JetBrains Mono';color:var(--cyan);margin-bottom:.8rem;}
.stat{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:1.3rem;}
.stat b{display:block;font-family:'Space Grotesk';font-size:2rem;}
.stat span{font-family:'JetBrains Mono';font-size:.78rem;color:var(--muted);}
.sec{margin:3.2rem 0 1.2rem;}
.sec h2{font-size:clamp(1.6rem,3vw,2.3rem);margin:0 0 .4rem;}
/* flash card */
.flash{background:var(--card);border:1px solid var(--border);border-radius:24px;padding:2rem;min-height:320px;position:relative;overflow:hidden;animation:flip .5s ease;}
.flash::before{content:"";position:absolute;inset:0 0 auto 0;height:4px;background:var(--grad);}
.flash.back{background:linear-gradient(160deg,#171f3a,#131C31);}
@keyframes flip{from{transform:rotateY(80deg);opacity:0;}to{transform:rotateY(0);opacity:1;}}
.flash .n{font-family:'JetBrains Mono';color:var(--cyan);font-size:.85rem;}
.flash h3{font-size:1.7rem;margin:.4rem 0 .6rem;}
.flash ol,.flash ul{padding-left:1.2rem;line-height:1.9;}
.prog{height:6px;background:var(--bg2);border-radius:9px;overflow:hidden;margin:1rem 0;}
.prog div{height:100%;background:var(--grad);transition:width .4s;}
/* flow */
.flow{display:flex;flex-wrap:wrap;gap:.6rem;align-items:stretch;}
.node{flex:1 1 150px;background:var(--card);border:1px solid var(--border);border-radius:14px;padding:.9rem;position:relative;}
.node b{font-family:'JetBrains Mono';color:var(--cyan);font-size:.8rem;}
.node div{color:var(--text);font-weight:500;margin-top:.2rem;}
.node:not(:last-child)::after{content:"";position:absolute;right:-.6rem;top:50%;width:.6rem;height:2px;background:var(--grad);}
/* diagram */
.diag{display:flex;flex-wrap:wrap;gap:.8rem;align-items:center;justify-content:center;}
.diag .box{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:.9rem 1.2rem;color:var(--text);font-weight:500;text-align:center;}
.diag .ar{font-family:'JetBrains Mono';color:var(--cyan);}
/* buttons */
.stButton>button,.stDownloadButton>button{border-radius:999px;border:1px solid var(--border);background:var(--bg2);color:var(--text);font-weight:600;padding:.5rem 1.4rem;transition:all .2s;}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--cyan);box-shadow:0 0 18px rgba(25,217,232,.3);color:var(--text);}
.stButton>button[kind="primary"]{background:var(--grad);border:none;color:#04101f;}
.stButton>button[kind="primary"]:hover{filter:brightness(1.1);color:#04101f;}
/* workspace */
.stTabs [data-baseweb="tab-list"]{gap:.4rem;border-bottom:1px solid var(--border);}
.stTabs [data-baseweb="tab"]{color:var(--muted);border-radius:10px 10px 0 0;}
.stTabs [aria-selected="true"]{color:var(--text);}
[data-testid="stFileUploader"] section{background:var(--card);border:1px dashed var(--border);border-radius:16px;}
.panel{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:1.2rem;}
.panel.warn{border-color:#d9a43a;background:linear-gradient(160deg,rgba(217,164,58,.12),var(--card));}
.panel.ok{border-color:var(--cyan);}
.mono{font-family:'JetBrains Mono';color:var(--cyan);font-size:.85rem;}
.result{display:flex;gap:1rem;align-items:center;border-radius:20px;padding:1rem 1.4rem;border:1px solid;}
.result.valid{border-color:#1fd18b;background:rgba(31,209,139,.1);}
.result.invalid{border-color:#ff5d73;background:rgba(255,93,115,.1);}
.result h3{margin:0;}
.result p{margin:.2rem 0 0;}
@media(max-width:700px){.node:not(:last-child)::after{display:none;}.flash{padding:1.3rem;}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def feature_card(tag, title, text):
    return f'<div class="card"><div class="ico">{tag}</div><h4>{title}</h4><p>{text}</p></div>'


def section(title, sub=""):
    html(f'<div class="sec"><h2>{title}</h2><p>{sub}</p></div>')


# ----------------------------------------------------------------------------
# Navbar
# ----------------------------------------------------------------------------
c_logo, c_nav = st.columns([1, 2.4])
with c_logo:
    html('<div class="brand"><i></i>PQC Document Security</div>')
with c_nav:
    st.radio("Navigasi", PAGES, key="nav", horizontal=True, label_visibility="collapsed")
st.divider()

page = st.session_state.nav


# ----------------------------------------------------------------------------
# HOME
# ----------------------------------------------------------------------------
def page_home():
    left, right = st.columns([1.25, 1], gap="large", vertical_alignment="center")
    with left:
        html(
            """<div class="hero"><span class="chip">ML-DSA-44 · NIST FIPS 204</span>
            <h1>Secure your digital documents.<br><span class="grad">Ready for the quantum era.</span></h1>
            <p>Protect document authenticity and integrity with next-generation post-quantum
            digital signatures powered by ML-DSA-44.</p></div>"""
        )
        b1, b2, _ = st.columns([1, 1, 0.6])
        b1.button("Explore How It Works", on_click=go, args=("How It Works",), use_container_width=True)
        b2.button("Open Workspace", type="primary", on_click=go, args=("Workspace",), use_container_width=True)
    with right:
        html(f'<div class="hero-art">{mascot("welcome", 300)}</div>')

    section("Why document security matters", "Dua pertanyaan yang harus bisa dijawab setiap dokumen penting.")
    a, b, c = st.columns(3)
    a.markdown(feature_card("AUT", "Keaslian", "Apakah dokumen benar-benar dibuat atau disetujui oleh pemilik kunci?"), unsafe_allow_html=True)
    b.markdown(feature_card("INT", "Integritas", "Apakah isi dokumen masih sama? Perubahan satu karakter saja membuat verifikasi gagal."), unsafe_allow_html=True)
    c.markdown(feature_card("PQC", "Era kuantum", "Komputer kuantum berpotensi melemahkan RSA dan ECDSA, sehingga standar baru disiapkan."), unsafe_allow_html=True)

    section("Core capabilities", "Semua fitur berikut dapat langsung dipakai di Workspace.")
    cols = st.columns(4)
    items = [
        ("KEY", "Key Generation", "Membuat pasangan public key dan private key."),
        ("SIG", "Digital Signing", "Membuat tanda tangan digital dengan private key."),
        ("VER", "Signature Verification", "Memeriksa keaslian dan integritas dokumen."),
        ("PQ", "Post-Quantum", "Menggunakan ML-DSA-44 berdasarkan NIST FIPS 204."),
    ]
    for col, it in zip(cols, items):
        col.markdown(feature_card(*it), unsafe_allow_html=True)

    section("Technology highlight")
    s1, s2, s3 = st.columns(3)
    for col, (v, l) in zip(
        [s1, s2, s3],
        [("ML-DSA-44", "algoritma tanda tangan"), ("FIPS 204", "standar NIST"), ("Lattice", "dasar matematika")],
    ):
        col.markdown(f'<div class="stat"><b class="grad">{v}</b><span>{l}</span></div>', unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# PENJELASAN
# ----------------------------------------------------------------------------
def page_explain():
    html('<div class="hero"><span class="chip">Understanding the technology</span><h1>Pahami konsepnya, <span class="grad">tanpa rumus.</span></h1></div>')

    section("What is a digital signature?")
    l, r = st.columns([1.4, 1], gap="large", vertical_alignment="center")
    with l:
        st.markdown(
            """
Digital signature adalah data kriptografis yang dibuat dari **isi dokumen** dan **private key** pemiliknya.
Siapa pun yang memegang public key dapat memeriksa apakah tanda tangan itu cocok dengan dokumen.

- **Fungsi:** membuktikan keaslian pembuat dan memastikan isi tidak berubah.
- **Beda dengan tanda tangan biasa:** tanda tangan biasa adalah gambar yang bisa disalin. Tanda tangan digital terikat pada isi dokumen, jadi berubah total jika dokumen berubah.
- **Mengapa perlu diverifikasi:** dokumen bisa dimodifikasi atau dipalsukan tanpa terlihat oleh mata.
"""
        )
    with r:
        html(f'<div class="hero-art">{mascot("thinking", 220)}</div>')

    section("What is post-quantum cryptography?")
    l, r = st.columns([1, 1.4], gap="large", vertical_alignment="center")
    with r:
        st.markdown(
            """
Post-quantum cryptography (PQC) adalah kriptografi yang dirancang agar tetap aman terhadap komputer klasik **maupun** komputer kuantum.

Algoritma tanda tangan yang banyak dipakai saat ini, seperti RSA dan ECDSA, secara teori dapat dipecahkan oleh komputer kuantum yang cukup besar.
Karena dokumen dan tanda tangan bisa perlu dipercaya bertahun-tahun, transisi ke algoritma baru perlu dipersiapkan lebih awal.
"""
        )
    with l:
        html(f'<div class="hero-art">{mascot("security", 220)}</div>')

    section("Meet ML-DSA-44")
    st.markdown(
        """
**ML-DSA** adalah *Module-Lattice-Based Digital Signature Algorithm*, standar NIST **FIPS 204**.
Keamanannya bertumpu pada masalah matematika di struktur *lattice* (kisi) yang sulit dipecahkan, bahkan oleh komputer kuantum.
**44** menunjukkan set parameter terkecil dalam standar ini (NIST security category 2), dengan ukuran kunci dan tanda tangan yang paling ringkas.

- **Private key:** rahasia, dipakai untuk membuat signature.
- **Public key:** boleh dibagikan, dipakai untuk memverifikasi.
"""
    )
    html(
        """<div class="diag"><div class="box">Private Key</div><span class="ar">+</span><div class="box">Dokumen</div>
        <span class="ar">→</span><div class="box">Digital Signature</div><span class="ar">+</span><div class="box">Public Key</div>
        <span class="ar">→</span><div class="box" style="border-color:#19D9E8">Verification</div></div>"""
    )


# ----------------------------------------------------------------------------
# HOW IT WORKS
# ----------------------------------------------------------------------------
STEPS = [
    {
        "n": "STEP 01", "title": "Create Your Cryptographic Identity", "pose": "welcome",
        "intro": "Buat pasangan public key dan private key terlebih dahulu.",
        "todo": ["Buka menu <b>Workspace → Key Management</b>.", "Klik <b>Generate Key Pair</b>.", "Tunggu proses pembuatan kunci.", "Download public key.", "Download private key."],
        "more": ["<b>Public key</b> digunakan untuk verifikasi.", "<b>Private key</b> digunakan untuk membuat digital signature.", "Private key harus dijaga kerahasiaannya."],
    },
    {
        "n": "STEP 02", "title": "Choose Your Document", "pose": "thinking",
        "intro": "Siapkan dokumen (.txt atau .pdf) yang ingin diberi tanda tangan digital.",
        "todo": ["Buka <b>Digital Signing</b>.", "Upload dokumen.", "Upload private key yang sesuai.", "Periksa informasi dokumen dan fingerprint."],
        "more": ["<b>Document fingerprint</b> adalah ringkasan SHA-256 dari isi dokumen.", "Dokumen yang sama selalu menghasilkan fingerprint yang sama.", "Satu perubahan kecil menghasilkan fingerprint yang sangat berbeda."],
    },
    {
        "n": "STEP 03", "title": "Create Your Digital Signature", "pose": "security",
        "intro": "Aplikasi memakai private key untuk menghasilkan digital signature dari dokumen.",
        "todo": ["Pastikan dokumen sudah diunggah.", "Pastikan private key sudah sesuai.", "Klik <b>Sign Document</b>.", "Download file signature (.sig)."],
        "more": ["Signature adalah data kriptografis yang terkait dengan dokumen dan kunci yang dipakai.", "Simpan file .sig bersama dokumen aslinya."],
    },
    {
        "n": "STEP 04", "title": "Verify Document Authenticity", "pose": "success",
        "intro": "Periksa apakah signature valid terhadap dokumen dan public key yang diberikan.",
        "todo": ["Buka <b>Verification</b>.", "Upload dokumen asli.", "Upload file signature.", "Upload public key.", "Klik <b>Verify Signature</b>."],
        "more": ["<b>VALID:</b> tanda tangan berhasil diverifikasi.", "<b>INVALID:</b> verifikasi gagal. Dokumen, signature, atau public key mungkin tidak sesuai."],
    },
]


def page_how():
    html('<div class="hero"><span class="chip">Interactive tutorial</span><h1>Empat langkah, <span class="grad">satu dokumen aman.</span></h1></div>')
    i = st.session_state.card
    s = STEPS[i]
    html(f'<div class="prog"><div style="width:{(i + 1) * 25}%"></div></div>')

    art, body = st.columns([1, 2.2], gap="large", vertical_alignment="center")
    with art:
        html(f'<div class="hero-art">{mascot(s["pose"], 200)}</div>')
    with body:
        if not st.session_state.flipped:
            todo = "".join(f"<li>{t}</li>" for t in s["todo"])
            html(f'<div class="flash"><span class="n">{s["n"]} / 04</span><h3>{s["title"]}</h3><p>{s["intro"]}</p><b style="color:#F5F7FF">Yang harus dilakukan</b><ol>{todo}</ol></div>')
        else:
            more = "".join(f"<li>{t}</li>" for t in s["more"])
            html(f'<div class="flash back"><span class="n">{s["n"]} · DETAIL</span><h3>{s["title"]}</h3><ul>{more}</ul></div>')

    p, f, n = st.columns([1, 1.4, 1])
    p.button("Previous", on_click=card_move, args=(-1,), disabled=i == 0, use_container_width=True)
    f.button("Lihat detail" if not st.session_state.flipped else "Kembali ke langkah", on_click=card_flip, use_container_width=True)
    n.button("Next", type="primary", on_click=card_move, args=(1,), disabled=i == 3, use_container_width=True)

    section("Alur lengkap")
    names = ["Generate Keys", "Prepare Document", "Digital Signing", "Download Signature", "Signature Verification", "Validation Result"]
    html('<div class="flow">' + "".join(f'<div class="node"><b>{k + 1:02d}</b><div>{t}</div></div>' for k, t in enumerate(names)) + "</div>")

    html('<div class="sec"><h2>Ready to secure your document?</h2></div>')
    st.button("Open Workspace", type="primary", on_click=go, args=("Workspace",), key="cta_how")


# ----------------------------------------------------------------------------
# WORKSPACE
# ----------------------------------------------------------------------------
def ws_keys():
    st.subheader("Key Management")
    st.write("Generate pasangan public key dan private key menggunakan ML-DSA-44.")

    if st.button("Generate Key Pair", type="primary"):
        with st.spinner("Generating key pair..."):
            public_key, private_key = generate_keypair()
            st.session_state.public_key = public_key
            st.session_state.private_key = private_key
        st.success("Key pair berhasil dibuat!")

    if st.session_state.public_key is None:
        html(
            f'<div class="panel" style="display:flex;gap:1.2rem;align-items:center">{mascot("thinking", 120)}'
            "<div><h4 style='margin:0'>Belum ada key pair</h4><p>Klik Generate Key Pair untuk membuat kunci pertama Anda.</p></div></div>"
        )
        return

    st.markdown("&nbsp;")
    col1, col2 = st.columns(2)
    with col1:
        html(f'<div class="panel ok"><span class="mono">PUBLIC KEY · aktif</span><h4>Untuk verifikasi</h4><p>Ukuran: {len(st.session_state.public_key)} bytes. Aman dibagikan.</p></div>')
        st.download_button("Download Public Key", st.session_state.public_key, "public_key.pub", "application/octet-stream")
    with col2:
        html(f'<div class="panel warn"><span class="mono" style="color:#d9a43a">PRIVATE KEY · rahasia</span><h4>Untuk membuat signature</h4><p>Ukuran: {len(st.session_state.private_key)} bytes. Jangan dibagikan kepada siapa pun.</p></div>')
        st.download_button("Download Private Key", st.session_state.private_key, "private_key.sk", "application/octet-stream")
    st.info("Simpan private key dengan aman. Key pair hanya tersimpan di sesi browser ini sampai halaman dimuat ulang.")


def ws_sign():
    st.subheader("Digital Signing")
    st.write("Tanda tangani dokumen menggunakan algoritma ML-DSA-44.")

    uploaded_document = st.file_uploader("Upload Dokumen", type=["txt", "pdf"], key="sign_document")
    uploaded_private_key = st.file_uploader("Upload Private Key (.sk)", type=["sk"], key="sign_private_key")

    if uploaded_document is not None:
        document = uploaded_document.getvalue()
        html(f'<div class="panel"><span class="mono">DOCUMENT</span><h4>{uploaded_document.name}</h4><p>Ukuran: {len(document)} bytes</p></div>')
        if len(document) > 0:
            st.code(get_fingerprint(document), language="text")
            st.caption("SHA-256 Document Fingerprint")

    if st.button("Sign Document", type="primary"):
        if uploaded_document is None:
            st.error("Silakan upload dokumen terlebih dahulu.")
        elif uploaded_private_key is None:
            st.error("Silakan upload private key terlebih dahulu.")
        else:
            document = uploaded_document.getvalue()
            private_key = uploaded_private_key.getvalue()
            try:
                with st.spinner("Signing document..."):
                    signature = sign_document(document, private_key)
                html(
                    f'<div class="result valid">{mascot("success", 90)}<div><h3>Dokumen berhasil ditandatangani</h3>'
                    f"<p>Signature Size: {len(signature)} bytes</p></div></div>"
                )
                st.download_button(
                    "Download Digital Signature", signature, uploaded_document.name + ".sig", "application/octet-stream"
                )
            except ValueError as error:
                st.error(str(error))
            except Exception as error:
                st.error(f"Terjadi kesalahan saat signing: {error}")


def ws_verify():
    st.subheader("Signature Verification")
    st.write("Verifikasi keaslian dan integritas dokumen menggunakan algoritma ML-DSA-44.")

    doc_f = st.file_uploader("Upload Dokumen", type=["txt", "pdf"], key="verify_document")
    sig_f = st.file_uploader("Upload Digital Signature (.sig)", type=["sig"], key="verify_signature")
    pub_f = st.file_uploader("Upload Public Key (.pub)", type=["pub"], key="verify_public_key")

    if st.button("Verify Signature", type="primary"):
        if doc_f is None:
            st.error("Silakan upload dokumen.")
        elif sig_f is None:
            st.error("Silakan upload signature.")
        elif pub_f is None:
            st.error("Silakan upload public key.")
        else:
            with st.spinner("Verifying signature..."):
                result = verify_document(doc_f.getvalue(), sig_f.getvalue(), pub_f.getvalue())
            if result:
                html(
                    f'<div class="result valid">{mascot("success", 100)}<div><h3>VALID SIGNATURE</h3>'
                    "<p>Dokumen dan tanda tangan digital cocok. Integritas dokumen terverifikasi.</p></div></div>"
                )
            else:
                html(
                    f'<div class="result invalid">{mascot("thinking", 100)}<div><h3>INVALID SIGNATURE</h3>'
                    "<p>Dokumen mungkin telah dimodifikasi, signature tidak cocok, atau public key salah.</p></div></div>"
                )


def ws_info():
    st.subheader("Algorithm Information")
    a, b, c = st.columns(3)
    for col, (v, l) in zip(
        [a, b, c],
        [("ML-DSA-44", "algoritma"), ("FIPS 204", "standar NIST"), ("Lattice-based", "jenis tanda tangan digital")],
    ):
        col.markdown(f'<div class="stat"><b class="grad" style="font-size:1.5rem">{v}</b><span>{l}</span></div>', unsafe_allow_html=True)
    st.markdown("&nbsp;")
    x, y, z = st.columns(3)
    x.markdown(feature_card("01", "Key generation", "Menghasilkan private key rahasia dan public key yang dapat dibagikan."), unsafe_allow_html=True)
    y.markdown(feature_card("02", "Digital signing", "Private key dan isi dokumen diolah menjadi signature."), unsafe_allow_html=True)
    z.markdown(feature_card("03", "Verification", "Public key, dokumen, dan signature diperiksa. Hasilnya valid atau invalid."), unsafe_allow_html=True)
    st.caption("Ukuran key dan signature yang sebenarnya ditampilkan di Key Management dan Digital Signing setelah proses dijalankan.")


def page_workspace():
    html('<div class="hero"><h1 style="font-size:2.4rem">Workspace</h1></div>')
    t1, t2, t3, t4 = st.tabs(["Key Management", "Digital Signing", "Verification", "Algorithm Information"])
    with t1:
        ws_keys()
    with t2:
        ws_sign()
    with t3:
        ws_verify()
    with t4:
        ws_info()


{"Home": page_home, "Penjelasan": page_explain, "How It Works": page_how, "Workspace": page_workspace}[page]()
