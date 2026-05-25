import streamlit as st
import pandas as pd
st.title("Hello,Kavya")
st.write("welcome to my app kavya")
name=st.text_input("eneter tou name:")
st.write("hello",name)
age=st.number_input("enter the age:")
st.write("your age is",age)
show=st.checkbox("show data")
if show:
    st.write("displaying data")

option=st.selectbox("choose your fav language",["python","java","c++"])
if option:
    
    
    st.write("your fav langaege is",option)


st.sidebar.title("Menu")

choice = st.sidebar.selectbox(
    "Choose",
    ["Home", "About"]
)

data={
    "name":["kaavya","sneha"],
    "age":[20,22]
}
df=pd.DataFrame(data)
st.write(df)


st.image("c:\\Users\\boddu mani sankar\\OneDrive\\Videos\\Pictures\\sai.jpeg",caption="sai baba",width=300)
