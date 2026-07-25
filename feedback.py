import streamlit as st

def show_feedback():
   
    if "feedback_submitted" not in st.session_state:# initialize it
        st.session_state.feedback_submitted = False

    if st.session_state.feedback_submitted:#if feedback message is submited than show success message
        st.success("Thank you for your feedback!")
        return

    st.write(" Was this answer helpful?")

    choice = st.radio(
        "",
        ["👍 Yes", "👎 No"],
        horizontal=True,
        key="feedback_choice"
    )

    if choice == "👍 Yes":
        if st.button("Submit", key="feedback_submit"):
            st.session_state.feedback_submitted = True
            st.rerun() # refresh page

    else:
        comment = st.text_area("Tell us how we can improve", key="feedback_comment") #unique key is nessacory for text area no any error accure

        if st.button("Submit Feedback", key="feedback_submit_no"):
            st.session_state.feedback_submitted = True
            st.rerun()