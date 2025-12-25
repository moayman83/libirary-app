import streamlit as st
import auth, books , borrow, notifications

st.set_page_config(page_title="LMS")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""

# ---------------- LOGIN ----------------
if not st.session_state.logged_in:
    st.title("Library Management System")

    choice = st.selectbox("Choose", ["Login", "Register"])
    username = st.text_input("Username")
    role = st.selectbox("Role", ["Admin", "Librarian", "Member"])

    if choice == "Register":
        if st.button("Register"):
            if auth.register_user(username, role):
                st.success("Account created")
            else:
                st.error("User already exists")

    if choice == "Login":
        if st.button("Login"):
            if auth.login_user(username, role):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.role = role
                st.rerun()
            else:
                st.error("Invalid login")

# ---------------- DASHBOARD ----------------
else:
    st.sidebar.write(f"User: {st.session_state.username}")
    st.sidebar.write(f"Role: {st.session_state.role}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    # MEMBER
    if st.session_state.role == "Member":
        st.header("Search Books")
        keyword = st.text_input("Search")
        if st.button("Search"):
            st.dataframe(books.search_books(keyword))

        book_id = st.number_input("Book ID", step=1)
        if st.button("Borrow Book"):
            borrow.borrow_book(st.session_state.username, book_id)
            st.success("Book borrowed")

    # LIBRARIAN
    if st.session_state.role == "Librarian":
        st.header("Manage Books")
        title = st.text_input("Book Title")
        if st.button("Add Book"):
            books.add_book(title)
            st.success("Book added")

        st.dataframe(books.get_all_books())

    # ADMIN
    if st.session_state.role == "Admin":
        st.header("Admin Panel")
        st.subheader("Users")
        st.dataframe(auth.get_all_users())

        st.subheader("Books")
        st.dataframe(books.get_all_books())

        st.subheader("Overdue Books")
        st.dataframe(notifications.check_due_books())