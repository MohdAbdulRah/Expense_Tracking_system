import streamlit as st 
import requests
import pandas as pd

API_URL = 'http://localhost:8000/expenses'

st.title("Expense Management System")

tab1,tab2,tab3 = st.tabs(["Add or Upadte","Analytics By Date","Analytics By Month"])
CATEGORIES = ['Food','Entertainment','Rent','Shopping','Other']

with tab1:
    expense_date = st.date_input("Enter Date : ",label_visibility='collapsed')
    url = f"{API_URL}/{expense_date}"
    try:
        response = requests.get(url)
        response.raise_for_status()  # raise error if not 200
        data = response.json()       # get JSON response

        if data:
            st.write("Expenses:")
            # st.table(data)          # show in table
            with st.form(key = 'Expense Form'):
              col1,col2,col3 = st.columns(3)
              with col1:
                  st.text("Amount")
              with col2:
                  st.text("Category")
              with col3:
                  st.text("Notes")
              expenses = []
              for i in range(5):
                 amt =0.0
                 cat=0
                 notes=""
                 if(i<len(data)):
                     amt = data[i]['amount']
                     cat = CATEGORIES.index(data[i]['category'])
                     notes = data[i]['notes']
                 col1,col2,col3 = st.columns(3)
                 with col1:
                     amt_input = st.number_input(label="Amount",min_value=0.0,step=1.0,value=amt,key=f"amount_{i}",label_visibility='collapsed')
                 with col2:
                     cat_input = st.selectbox(label="Category",options=CATEGORIES,index=cat, key=f"category{i}",label_visibility='collapsed')
                 with col3:
                     note_input = st.text_input(label="Notes", value=notes,key=f"notes{i}",label_visibility='collapsed')
                 expenses.append({
                     "amount" : amt_input,
                     "category" : cat_input,
                     "notes" : note_input
                 })
              submitted = st.form_submit_button("Submit")
              if submitted:
                  url = f"{API_URL}/{expense_date}"
                  filtered_expenses = [expense for expense in expenses if expense['amount'] > 0]
                  response = requests.post(url,json=filtered_expenses)
                  response.raise_for_status()  # raise error if not 200
                  data = response.json()  
                  st.success("Form submitted!")
        else:
            st.info("No expenses found")
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching data: {e}")

with tab2:
    col1,col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Enter Start Date")
    with col2:
        end_date = st.date_input("Enter end Date")
    if start_date and end_date:
        url = "http://localhost:8000/analytics"
        date_range = {
            "start_date" : str(start_date),
            "end_date" : str(end_date)
        }
        response = requests.post(url,json=date_range)
        data = response.json()
        if len(data) == 0:
            st.write("No Expense between the precribed dates")
        else:
            
            total = 0
            for i in data:
                total = total + i['total']
            df = pd.DataFrame(data)
            st.bar_chart(df.set_index("category"))
            col1,col2,col3 = st.columns(3)
            with col1:
                st.text("Total")
            with col2:
                st.text("Category")
            with col3:
                st.text("Percentage")
            for i in data:
                col1,col2,col3 = st.columns(3)
                with col1: 
                    st.text(i['total'])
                with col2:
                    st.text(i['category'])
                with col3:
                    st.text(round((i['total']/total)*100,2))
    else :
       st.write("Something went wrong")

with tab3:
    try:
        url = "http://localhost:8000/analytics_by_month"
        response = requests.get(url)
        data = response.json()
        df = pd.DataFrame(data)
        st.bar_chart(df.set_index("month_name"))
        total = 0
        for i in data:
            total = total + i['Total']
        col1,col2,col3 = st.columns(3)
        with col1:
            st.text("Total")
        with col2:
            st.text("Month Name")
        with col3:
            st.text("Percentage")
        for i in data:
            col1,col2,col3 = st.columns(3)
            with col1: 
                st.text(round(i['Total'],2))
            with col2:
                st.text(i['month_name'])
            with col3:
                st.text(round((i['Total']/total)*100,2))
    except Exception as e:
        st.write(e)
        



