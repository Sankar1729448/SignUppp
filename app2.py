import streamlit as st
import mysql.connector


connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="kavya1729",
    database="signupp_db"
)

cursor = connection.cursor()


st.title("Signup Form")



name = st.text_input("Enter Your Name")

email = st.text_input("Enter Your Email")

password = st.text_input(
    "Enter Your Password",
    type="password"
)


if st.button("Sign Up"):

    # CHECK EMPTY FIELDS
    if name == "" or email == "" or password == "":
        st.error("Please Fill All Fields")

    else:

        query = """
        INSERT INTO users(name, email, password)
        VALUES(%s, %s, %s)
        """

        values = (name, email, password)

        cursor.execute(query, values)

        connection.commit()

        st.success("Signup Successful ✅")

        st.write("Thanks For Signing Up To My App!")