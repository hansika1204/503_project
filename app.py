import streamlit as st

# Page config
st.set_page_config(page_title="Bank App", page_icon="🏦", layout="wide")

# Custom CSS for styling
st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
        }
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            border-radius: 8px;
            height: 3em;
            width: 100%;
        }
        .card {
            padding: 20px;
            border-radius: 10px;
            background-color: white;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        }
    </style>
""", unsafe_allow_html=True)


# Business Logic
class BankApplication:
    bank_name = 'SBI'

    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount < self.balance:
            self.balance -= amount
            return f"✅ Withdrawn ₹{amount}. Balance: ₹{self.balance}"
        return "❌ Insufficient balance"

    def deposit(self, amount):
        self.balance += amount
        return f"✅ Deposited ₹{amount}. Balance: ₹{self.balance}"

    def update_mob_num(self, new_num):
        self.mobile_number = new_num
        return f"📱 Updated: {self.mobile_number}"

    def check_balance(self):
        return f"💰 Balance: ₹{self.balance}"


# Session state
if "account" not in st.session_state:
    st.session_state.account = None


# Title
st.title("🏦 Smart Bank Dashboard")

# Sidebar navigation
menu = st.sidebar.radio("Navigation", ["Create Account", "Dashboard"])

# ------------------ CREATE ACCOUNT ------------------
if menu == "Create Account":
    st.subheader("🧾 Open New Account")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=1)

    with col2:
        account_number = st.text_input("Account Number")
        mobile_number = st.text_input("Mobile Number")

    balance = st.number_input("Initial Deposit", min_value=0)

    if st.button("Create Account"):
        st.session_state.account = BankApplication(
            name, account_number, age, mobile_number, balance
        )
        st.success("🎉 Account created successfully!")


# ------------------ DASHBOARD ------------------
elif menu == "Dashboard":
    if st.session_state.account:
        acc = st.session_state.account

        st.subheader(f"👋 Welcome, {acc.name}")

        # Account Info Cards
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="card">
                <h4>💰 Balance</h4>
                <h2>₹{acc.balance}</h2>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="card">
                <h4>📱 Mobile</h4>
                <h2>{acc.mobile_number}</h2>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="card">
                <h4>🏦 Bank</h4>
                <h2>{acc.bank_name}</h2>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Operations
        option = st.selectbox("Select Action", ["Deposit", "Withdraw", "Update Mobile"])

        if option == "Deposit":
            amount = st.number_input("Enter amount", min_value=1)
            if st.button("Deposit"):
                st.success(acc.deposit(amount))

        elif option == "Withdraw":
            amount = st.number_input("Enter amount", min_value=1)
            if st.button("Withdraw"):
                result = acc.withdraw(amount)
                if "✅" in result:
                    st.success(result)
                else:
                    st.error(result)

        elif option == "Update Mobile":
            new_num = st.text_input("New Mobile Number")
            if st.button("Update"):
                st.success(acc.update_mob_num(new_num))

    else:
        st.warning("⚠️ Please create an account first.")