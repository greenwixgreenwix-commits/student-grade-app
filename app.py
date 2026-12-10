import streamlit as st

st.title("🛒 Online Shop")

st.write("Электроника интернет-дүкені")

products = {
    "Құлаққап": 5000,
    "Пернетақта": 12000,
    "Тінтуір": 4500,
    "Монитор": 65000
}

product = st.selectbox(
    "Тауарды таңдаңыз",
    list(products.keys())
)

price = products[product]

st.write("Тауар бағасы:", price, "тг")

quantity = st.number_input(
    "Тауар саны",
    min_value=1,
    max_value=100,
    value=1
)

discount = st.checkbox("10% жеңілдік")

total = price * quantity

if discount:
    total = total * 0.9

st.metric("Жалпы төлем", f"{total:.0f} тг")

if st.button("Тапсырыс беру"):
    st.success("Тапсырысыңыз қабылданды!")
    st.balloons()
