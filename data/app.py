import streamlit as st
import pandas as pd
from detector import analyze_message


# -----------------------------------
# Page configuration
# -----------------------------------

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide"
)


# -----------------------------------
# Session history
# -----------------------------------

if "history" not in st.session_state:
    st.session_state.history = []


# -----------------------------------
# Header
# -----------------------------------

st.title("🛡️ ScamShield AI")

st.subheader(
    "Digital Scam Message Detector"
)

st.write(
    "Analyze suspicious SMS, emails and messages "
    "using Machine Learning and rule-based detection."
)

st.divider()


# -----------------------------------
# Sidebar
# -----------------------------------

with st.sidebar:

    st.header("⚙️ About")

    st.write(
        """
        ScamShield AI uses:

        • TF-IDF text features  
        • Logistic Regression  
        • Suspicious phrase detection  
        • URL detection  
        • Risk classification
        """
    )

    st.divider()

    st.info(
        "Never share OTP, PIN, password, CVV "
        "or banking information with unknown people."
    )


# -----------------------------------
# Message input
# -----------------------------------

st.header("🔍 Analyze a Message")

message = st.text_area(
    "Paste the suspicious message here:",
    height=180,
    placeholder=(
        "Example: Congratulations! You won ₹50,000. "
        "Click this link to claim your prize."
    )
)


# -----------------------------------
# Analyze button
# -----------------------------------

if st.button(
    "🚨 Analyze Message",
    use_container_width=True
):

    if not message.strip():

        st.warning(
            "Please enter a message first."
        )

    else:

        result = analyze_message(message)

        # Save history
        st.session_state.history.append({
            "Message": message,
            "Prediction": result["prediction"],
            "Risk": result["risk"],
            "Scam Probability": round(
                result["scam_probability"],
                2
            )
        })

        st.divider()

        # -----------------------------------
        # Prediction
        # -----------------------------------

        if result["prediction"] == "SCAM":

            st.error(
                "🚨 SCAM MESSAGE DETECTED"
            )

        else:

            st.success(
                "✅ MESSAGE APPEARS SAFE"
            )

        # -----------------------------------
        # Metrics
        # -----------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Scam Probability",
                f"{result['scam_probability']:.2f}%"
            )

        with col2:
            st.metric(
                "Safe Probability",
                f"{result['safe_probability']:.2f}%"
            )

        with col3:
            st.metric(
                "Risk Level",
                result["risk"]
            )

        st.divider()

        # -----------------------------------
        # Suspicious patterns
        # -----------------------------------

        st.subheader(
            "🔎 Suspicious Patterns"
        )

        if result["suspicious_patterns"]:

            for pattern in result["suspicious_patterns"]:

                st.warning(
                    f"⚠️ {pattern}"
                )

        else:

            st.success(
                "No common suspicious patterns detected."
            )

        # -----------------------------------
        # Links
        # -----------------------------------

        st.subheader("🔗 Links Detected")

        if result["links"]:

            for link in result["links"]:
                st.write(link)

        else:

            st.write(
                "No links detected."
            )

        # -----------------------------------
        # Safety advice
        # -----------------------------------

        st.subheader(
            "🛡️ Safety Recommendation"
        )

        if result["risk"] == "HIGH":

            st.error(
                """
                Do not click links or send money.

                Do not provide:
                • OTP
                • PIN
                • Password
                • CVV
                • Bank details

                Verify the sender through an official
                website or trusted contact.
                """
            )

        elif result["risk"] == "MEDIUM":

            st.warning(
                """
                Be careful with this message.

                Verify the sender independently before
                clicking links or providing information.
                """
            )

        else:

            st.success(
                """
                No strong scam indicators were detected.

                However, always verify unexpected
                requests independently.
                """
            )


# -----------------------------------
# History
# -----------------------------------

st.divider()

st.header("📊 Analysis History")

if st.session_state.history:

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    if st.button("🗑️ Clear History"):

        st.session_state.history = []

        st.rerun()

else:

    st.info(
        "No messages analyzed yet."
    )


# -----------------------------------
# Footer
# -----------------------------------

st.divider()

st.caption(
    "ScamShield AI | Machine Learning Project"
)