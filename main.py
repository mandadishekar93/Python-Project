import streamlit as st

st.set_page_config(page_title="Contacts Management System", page_icon="📒")

st.title("📒 Contacts Management System")
st.write("Manage Your Contacts")

# Initialize contacts
if "contacts" not in st.session_state:
    st.session_state.contacts = {}

contacts = st.session_state.contacts

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "View Contacts",
        "Add Contact",
        "Search Contact",
        "Update Contact",
        "Delete Contact"
    ]
)

# 1. View Contacts
if menu == "View Contacts":

    st.subheader("All Contacts")

    if contacts:
        for name, details in contacts.items():
            st.write("--------------------")
            st.write("Name:", name)
            st.write("Phone:", details["phone"])
            st.write("Email:", details["email"])
    else:
        st.warning("No contacts found")


# 2. Add Contact
elif menu == "Add Contact":

    st.subheader("Add New Contact")

    name = st.text_input("Enter Name")
    phone = st.text_input("Enter Phone Number")
    email = st.text_input("Enter Email")

    if st.button("Add Contact"):

        if name.strip() == "" or phone.strip() == "" or email.strip() == "":
            st.warning("Please enter all details")

        elif name in contacts:
            st.error("Contact already exists")

        else:
            contacts[name] = {
                "phone": phone,
                "email": email
            }

            st.success("Contact added successfully")
            st.balloons()


# 3. Search Contact
elif menu == "Search Contact":

    st.subheader("Search Contact")

    search_name = st.text_input("Enter Name")

    if st.button("Search"):

        if search_name in contacts:

            st.success("Contact Found")

            st.write("Name:", search_name)
            st.write("Phone:", contacts[search_name]["phone"])
            st.write("Email:", contacts[search_name]["email"])

        else:
            st.error("Contact Not Found")
            


# 4. Update Contact
elif menu == "Update Contact":

    st.subheader("Update Contact")

    if contacts:

        name = st.selectbox("Select Contact", list(contacts.keys()))

        phone = st.text_input(
            "Enter New Phone",
            value=contacts[name]["phone"]
        )

        email = st.text_input(
            "Enter New Email",
            value=contacts[name]["email"]
        )

        if st.button("Update Contact"):

            contacts[name] = {
                "phone": phone,
                "email": email
            }

            st.success("Contact Updated Successfully")

    else:
        st.warning("No contacts available")
        st.balloons()

# 5. Delete Contact
elif menu == "Delete Contact":

    st.subheader("Delete Contact")

    if contacts:

        name = st.selectbox("Select Contact", list(contacts.keys()))

        if st.button("Delete Contact"):

            del contacts[name]

            st.success("Contact Deleted Successfully")

    else:
        st.warning("No contacts available")
        st.snow()