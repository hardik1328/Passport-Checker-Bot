import streamlit as st
from verifier import PassportVerifier
from styles import apply_custom_styles


@st.cache_resource
def get_verifier():
    return PassportVerifier()


def main():
    st.set_page_config(
        page_title="PassPort Checker Bot | Verification",
        page_icon="🛡️",
        layout="centered"
    )

    apply_custom_styles()

    if "verification_result" not in st.session_state:
        st.session_state.verification_result = None

    st.markdown('<h1 class="main-title">SafePass</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Secure Local Passport Identity Verification</p>', unsafe_allow_html=True)

    verifier = get_verifier()

    tab1, tab2 = st.tabs(["📸 Image Upload", "⌨️ Manual Entry"])

    # ================= IMAGE TAB =================
    with tab1:
        st.subheader("Verify via Passport Photo")

        uploaded_file = st.file_uploader(
            "Select a clear image of the passport",
            type=["jpg", "jpeg", "png"],
            key="passport_uploader"
        )

        if uploaded_file is not None:
            st.image(uploaded_file, caption="Uploaded Passport", width="stretch")

            if st.button("Click to Verify (Image)", key="verify_image_btn"):
                with st.spinner("🔍 Reading passport and verifying identity..."):
                    st.session_state.verification_result = verifier.verify(uploaded_file)

        if st.session_state.verification_result is not None:
            if st.session_state.verification_result.startswith("YES"):
                st.success(st.session_state.verification_result)
                st.balloons()
            else:
                st.error(st.session_state.verification_result)

    # ================= MANUAL TAB =================
    with tab2:
        st.subheader("Verify via Passport Number")

        pass_num = st.text_input("Enter Passport Number", placeholder="e.g. J8369854")

        if st.button("Check Database", key="manual_check_btn"):
            result = verifier.verify_by_number(pass_num)

            if result.startswith("YES"):
                st.success(result)
                st.balloons()
            else:
                st.error(result)

    st.sidebar.title("System Status")
    st.sidebar.success("✅ Offline OCR Mode Active")
    st.sidebar.info("Verification is 100% local and secure.")


if __name__ == "__main__":
    main()
