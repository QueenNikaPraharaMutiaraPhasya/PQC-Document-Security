import streamlit as st

from crypto_service import (
    generate_keypair,
    sign_document,
    verify_document,
    get_fingerprint
)

from crypto_service import generate_keypair

st.set_page_config(
    page_title="PQC Document Security",
    page_icon="🔐",
    layout="wide"
)

# Inisialisasi session state
if "public_key" not in st.session_state:
    st.session_state.public_key = None

if "private_key" not in st.session_state:
    st.session_state.private_key = None


# Header
st.title("🔐 PQC Document Security")

st.caption(
    "Post-Quantum Digital Signature using ML-DSA-44"
)

st.info(
    "Aplikasi ini menggunakan algoritma ML-DSA-44 "
    "untuk membuat dan memverifikasi tanda tangan digital."
)

st.divider()

# Dashboard
st.subheader("Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Algorithm", "ML-DSA-44")

with col2:
    st.metric("Key Generation", "Available")

with col3:
    st.metric("Signature Verification", "Available")

st.divider()

# Fitur aplikasi
tab1, tab2, tab3 = st.tabs([
    "🔑 Key Generation",
    "✍️ Digital Signing",
    "🛡️ Verification"
])


# TAB 1: KEY GENERATION
with tab1:

    st.header("Key Generation")

    st.write(
        "Generate pasangan public key dan private key "
        "menggunakan algoritma ML-DSA-44."
    )

    if st.button("Generate Key Pair", type="primary"):

        with st.spinner("Generating key pair..."):

            public_key, private_key = generate_keypair()

            st.session_state.public_key = public_key
            st.session_state.private_key = private_key

        st.success("Key pair berhasil dibuat!")

    # Menampilkan hasil jika kunci sudah tersedia
    if st.session_state.public_key is not None:

        st.divider()

        st.subheader("Key Generation Result")

        col1, col2 = st.columns(2)

        with col1:
            st.success("Public Key Generated")
            st.write(
                f"Ukuran: {len(st.session_state.public_key)} bytes"
            )

            st.download_button(
                label="Download Public Key",
                data=st.session_state.public_key,
                file_name="public_key.pub",
                mime="application/octet-stream"
            )

        with col2:
            st.warning("Private Key Generated")
            st.write(
                f"Ukuran: {len(st.session_state.private_key)} bytes"
            )

            st.download_button(
                label="Download Private Key",
                data=st.session_state.private_key,
                file_name="private_key.sk",
                mime="application/octet-stream"
            )

        st.info(
            "Simpan private key dengan aman. "
            "Jangan membagikannya kepada orang lain."
        )



# TAB 2: DIGITAL SIGNING
with tab2:

    st.header("Digital Signing")

    st.write(
        "Tanda tangani dokumen menggunakan algoritma ML-DSA-44."
    )

    st.divider()

    uploaded_document = st.file_uploader(
        "Upload Dokumen",
        type=["txt", "pdf"],
        key="sign_document"
    )

    uploaded_private_key = st.file_uploader(
        "Upload Private Key (.sk)",
        type=["sk"],
        key="sign_private_key"
    )

    if uploaded_document is not None:

        document = uploaded_document.getvalue()

        st.write("### Document Information")
        st.write("Nama:", uploaded_document.name)
        st.write("Ukuran:", f"{len(document)} bytes")

        if len(document) > 0:
            fingerprint = get_fingerprint(document)
            st.code(fingerprint, language="text")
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

                    signature = sign_document(
                        document,
                        private_key
                    )

                st.success("Dokumen berhasil ditandatangani!")

                st.write("### Signature Information")

                st.write(
                    "Signature Size:",
                    f"{len(signature)} bytes"
                )

                signature_name = uploaded_document.name + ".sig"

                st.download_button(
                    label="Download Digital Signature",
                    data=signature,
                    file_name=signature_name,
                    mime="application/octet-stream"
                )

            except ValueError as error:
                st.error(str(error))

            except Exception as error:
                st.error(
                    f"Terjadi kesalahan saat signing: {error}"
                )
                
# TAB 3: VERIFICATION
with tab3:

    st.header("Signature Verification")

    st.write(
        "Verifikasi keaslian dan integritas dokumen "
        "menggunakan algoritma ML-DSA-44."
    )

    st.divider()

    uploaded_verify_document = st.file_uploader(
        "Upload Dokumen",
        type=["txt", "pdf"],
        key="verify_document"
    )

    uploaded_signature = st.file_uploader(
        "Upload Digital Signature (.sig)",
        type=["sig"],
        key="verify_signature"
    )

    uploaded_public_key = st.file_uploader(
        "Upload Public Key (.pub)",
        type=["pub"],
        key="verify_public_key"
    )

    if st.button("Verify Signature", type="primary"):

        if uploaded_verify_document is None:
            st.error("Silakan upload dokumen.")

        elif uploaded_signature is None:
            st.error("Silakan upload signature.")

        elif uploaded_public_key is None:
            st.error("Silakan upload public key.")

        else:

            document = uploaded_verify_document.getvalue()
            signature = uploaded_signature.getvalue()
            public_key = uploaded_public_key.getvalue()

            with st.spinner("Verifying signature..."):

                result = verify_document(
                    document,
                    signature,
                    public_key
                )

            st.divider()

            st.subheader("Verification Result")

            if result:
                st.success(
                    "VALID: Dokumen dan tanda tangan digital cocok."
                )

                st.write(
                    "Integritas dokumen terverifikasi."
                )

            else:
                st.error(
                    "INVALID: Tanda tangan tidak valid!"
                )

                st.write(
                    "Dokumen mungkin telah dimodifikasi, "
                    "signature tidak cocok, atau public key salah."
                )

