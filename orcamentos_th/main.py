import streamlit as st
import bcrypt as bc

# --- Hash password with bcrypt ---
def hash_bcrypt(password):
    # The salt password
    salt = bc.gensalt()
    
    # Hash the password with the generated salt
    hashed_password = bc.hashpw(password=password.encode('utf-8'), salt=salt)
    
    return hashed_password.decode('utf-8')


# --- Configs ---
st.set_page_config(
    page_title="Orçamentos",
    page_icon="💰",
    layout="centered",
)


with st.form(key="form-login", clear_on_submit=False):
        
    # --- Description ---
    st.title("SIGN-IN")
    st.caption("Please enter with your username and password.")
    st.divider()

    # -- Inputs --
    username = st.text_input(
        label="Username"
        )
    
    password = st.text_input(
        label="Password",
        type='password'
        )
    
    # --- Button ---
    submit = st.form_submit_button(
        label="Login",
        type="primary",
        width="stretch",
        key="auth-mail"
    )
    
    google_auth = st.form_submit_button(
            label="Continue with Google",
            type="secondary",
            width="stretch",
            icon=":material/mail:",
            key="google-auth"
            )
    
    remember = st.checkbox(label="Remember me", key="checkbox-remember")


if submit:
    if username == "" or password =="":
        st.toast(body="Username or password is empty.", icon="🚨")
    else:
        st.toast(body="Login success!", icon="✅") 
        
        print(hash_bcrypt(password=password))   