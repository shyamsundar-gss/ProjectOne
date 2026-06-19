import streamlit as st
import mysql.connector

con=mysql.connector.connect(
    host="localhost",
    user="root",
    password="shyamsundar@robokalam",
    database="shyam"
)
print("successfully connected to database")
cursor=con.cursor()


st.title("Get student information")
pin=st.text_input("Enter your pin number ")

verify="select * from student_information where pin =%s"
cursor.execute(verify,(pin,))
row = cursor.fetchone()
if row:
    st.success("student information is successfully found")
    st.write(f"NAME : {row[0]}")
    st.write(f"PIN NO : {row[1]}")
    st.write(f"NUMBER : {row[2]}")
    st.write(f"DATE OF BIRTH : {row[3]}")
    st.write(f"GENDER : {row[4]}")
    st.write(f"CITY : {row[5]}")
    st.write(f"LANGUAGES : {row[6]}")
    st.write(f"SEMESTER 1 CGPA : {row[7]}")
    st.write(f"SEMESTER 2 CGPA : {row[8]}")
    st.write(f"SEMESTER 3 CGPA : {row[9]}")
    st.write(f"SEMESTER 4 CGPA : {row[10]}")
    st.write(f"AVERAGE CGPA : {row[11]}")
else:
    st.error("no result is found")    