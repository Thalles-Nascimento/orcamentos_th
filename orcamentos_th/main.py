import criptografia as bc
import streamlit as st

# --- Configs ---
st.set_page_config(
    page_title="Orçamentos",
    page_icon="💰",
    layout="centered",
)


with st.form(key="form-login", clear_on_submit=False):
    # --- Description ---
    st.title("Login")
    st.caption("Acesse com seu login.")
    st.divider()

    # -- Inputs --
    username = st.text_input(label="Usuário")

    password = st.text_input(label="Senha", type="password")

    # --- Button ---
    submit = st.form_submit_button(
        label="Login", type="primary", width="stretch", key="auth-mail"
    )

    google_auth = st.form_submit_button(
        label="Entre com sua conta Google",
        type="secondary",
        width="stretch",
        icon=":material/mail:",
        key="google-auth",
        help="Faça login com uma conta Google",
    )

    remember = st.checkbox(label="Lembre-me", key="checkbox-remember")


if submit:
    if not username or not password:
        st.toast(body="Usuário e senha não podem ficar em brancos .")
    else:
        st.toast(body="Login realizado com sucesso!", icon="✅")

        print(bc.hash_bcrypt(password=password))
