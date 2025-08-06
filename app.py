import streamlit as st

st.title("CampusX")  # Displays the title at the top

col1, col2 = st.columns(2)  # Creates two columns side by side

with col1:
    st.image('campusx.jpg')  # Shows the image in the first column

with col2:
    st.write("""   # Writes the paragraph in the second column
    Applying for a passport under the Tatkal scheme...
    """)
st.header("course offered")
st.subheader("data science")
st.subheader("data analysis")
st.subheader("data engineering")
st.subheader("python")
st.subheader("sql")