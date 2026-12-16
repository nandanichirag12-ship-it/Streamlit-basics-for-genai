import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Python crash course",
    page_icon="🐍",
    layout = "wide"
)

# Title, Header, Subheader and Text

st.title("Python application crash course")
st.header("Streamlit Basics")
st.subheader("Build simple web applications with python")

st.write("Streamlit lets us turn python code into an interactive web applications.")
st.markdown("### Markdown also works here.")
st.caption("This is a small caption.")


# code, json and metric
st.code("print('Mera sathi momu!!')",language="python")
st.json({
    "course": "Python",
    "level": "Beginner"
})
st.metric("Students", 25, "+5")

# Sidebar
st.sidebar.title("Course Menu")
st.sidebar.write("Choose an option below :")

topic = st.sidebar.selectbox(
    "Choose a topic", # Message for user
    ["Python","Numpy","Pandas","AI Applications"]
    )

st.write(f"Selected topic is : {topic}")

# Text Input
name =st.text_input("What is your name?")
if name:
    st.write(f"Hello, {name}!")

# Number Input
age = st.number_input(
     "Enter your age :",
        min_value = 1,
        max_value = 100,
        value = 18 # This is a default value
)
if age:
    st.write(f"You are {age} years old.")


# Slider
confidence = st.slider(
    "Choose a confidence score :",
    min_value = 0,
    max_value = 100,
    value = 50
)
st.write(f"Conficence score is : {confidence}")

# Checkbox
show_details = st.checkbox("Show course details")
if show_details:
    st.info("This course prepares you to build python applications for AI.") # st.write can also work


# Radio buttons
experience = st.radio(
    "Your Python experience",
    ["Begineer","Intermediate","Advance"]
)

st.write(f"Selected experience : {experience}")

# selectbox and multiselect
language = st.selectbox(
    "Choose a programming language",
    ["Python","Java","JavaScript","C++"]
)
st.write(f"Selected language is : {language}")

# Multiselect
skills = st.multiselect(
    "Choose your skills",
    ["Pandas","Numpy","Matplotlib","Streamlit","Git"]
)
st.write(f"Selected skills : {skills}")


# Buttons
but = st.button("Click me!")
if but:
    st.success("Button clicked successfully!")  # st.write can also work


# Form
with st.form("Student form"):
    st.write("Student Registration")

    student_name=st.text_input("Student Name")
    student_email=st.text_input("Email")
    submitted=st.form_submit_button("Register")

    if submitted:
        st.success(f"Student {student_name} registered successfully with email {student_email}.")


# columns
col1,col2,col3 = st.columns(3)

with col1:
    st.info("Python")
with col2:
    st.info("Pandas")
with col3:
    st.info("Numpy")


# Expander
with st.expander("Show more details"):
    st.write("Expanders are useful when we want to hide details untill needed!")   

# Status message
st.success("Success message")
st.info("Information based message")
st.warning("Warning message")
st.error("Error message")

# Progress bar
st.progress(70)

# file uploader
uploaded_file =st.file_uploader(
    "Upload a text file",
    type = ["txt"]
)
if uploaded_file is not None:   # if uploaded_file: can also work
    content = uploaded_file.read().decode("utf-8")
    st.text_area(f"Uploaded content", content,height=150)


# file download
sample_text = "Hello from future AI/ML engineer."

st.download_button(
    label = "Download sample text",
    data = sample_text,
    file_name = "sample.txt",
    mime = "text/plain"         # argument 
)


