import streamlit as st
from datetime import date
from database import get_con
connection=get_con()
print("connected successfully")
cursor=connection.cursor()
into="insert into student_information values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
with st.sidebar:
   if st.button("info"): 
      st.switch_page(r"pages\student_info.py")   
avg=0
st.header("Student_Form")
with st.form("student form",clear_on_submit=True):
   name=st.text_input("Enter your name")
   pin=st.text_input("Enter your pin number")
   num=st.number_input("Enter your mobile number",min_value=0,step=1)
   dob=st.date_input("Enter your dob " ,min_value=date(1900,1,1),max_value=date.today())
   gen=st.radio("Gender",["Male","Female"])
   city=st.selectbox("City",["Siddipet","Nizamabad","Hyderabad","Warangal","Adilabad","Yadadhri Buvanagiri"])
   lang=st.multiselect("Technical Languages",["Java","Python","c","c++","html & css","javascript","php","c#"])
   sem_result=[]
   for i in range (1,5):
      result=st.slider(f"Enter your sem {i} gpa",0.00,10.00)
      sem_result.append(result)
      avg+=result
   button = st.form_submit_button("Submit")
if button:
   error=[]
   if not name.strip():
      error.append("name")
   if not pin.strip():
      error.append("pin number")   
   if not num:
      error.append("mobile number")
   if not dob:
      error.append("date of birth")
   if gen == "gender":
      error.append("gender")
   if city == "city":
      error.append("city")
   if lang == "language":
      error.append("technical languages")
   if error:
      st.error("please fill this sections : "+",".join(error))
   else:
      avg/=4
      lang=",".join(lang)
      data=(name,pin,num,dob,gen,city,lang,sem_result[0],sem_result[1],sem_result[2],sem_result[3],avg)  
      cursor.execute(into, data) 
      connection.commit()
      st.success("data successfully recorded to the database")
      st.success("submitted successfully")  
connection.close() 