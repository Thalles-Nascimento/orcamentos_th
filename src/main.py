import streamlit as st

import criptografia as bc


def app():
    # --- Configs ---
    st.set_page_config(
        page_title="Orçamentos",
        page_icon="💰",
        layout="centered",
    )

    with st.form(key="form-login", clear_on_submit=True):
        # --- Description ---
        st.title("Login", text_alignment="center")
        st.caption(
            "Bem-vindo ao sistema de orçamentos.", text_alignment="center"
        )

        # -- Inputs --
        username = st.text_input(label="Usuário", key="username")

        password = st.text_input(
            label="Senha", type="password", key="password"
        )

        # --- Button ---
        submit = st.form_submit_button(
            label="Login", type="primary", width="stretch", key="auth-mail"
        )

        # Colocar uma variável abaixo
        st.form_submit_button(
            label="Entre com sua conta Google",
            type="secondary",
            width="stretch",
            icon=":material/mail:",
            key="google-auth",
            help="Faça login com uma conta Google",
        )

        st.checkbox(label="Lembre-me", key="checkbox-remember")

    if submit:
        if not username or not password:
            st.error(body="Usuário e senha não podem ficar em brancos.")
        else:
            st.success(body="Login realizado com sucesso!")
            print(bc.hash_bcrypt(password=password))


if __name__ == "__main__":
    app()
