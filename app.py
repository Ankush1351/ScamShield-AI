import streamlit as st
import pandas as pd

from detector import analyze_message


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="ScamShield AI",
    page_icon="🛡️",
    layout="wide"
)


# -----------------------------------
# SESSION HISTORY
# -----------------------------------

if "history" not in st.session_state:

    st.session_state.history = []


# -----------------------------------
# HEADER
# -----------------------------------

st.title("🛡️ ScamShield AI")

st.subheader(
    "Digital Scam Message Detector"
)

st.write(
    "Analyze SMS, emails and suspicious messages "
    "using Machine Learning."
)

st.divider()


# -----------------------------------
# SIDEBAR
# -----------------------------------

with st.sidebar:

    st.header("🧠 How It Works")

    st.write(
        """
        ScamShield AI combines:

        • TF-IDF NLP  
        • Logistic Regression  
        • Suspicious phrase detection  
        • URL detection  
        • Risk analysis
        """
    )

    st.divider()

    st.warning(
        """
        Never share:

        • OTP
        • PIN
        • Password
        • CVV
        • Bank details
        """
    )


# -----------------------------------
# MESSAGE INPUT
# -----------------------------------

st.header("🔍 Analyze Message")

message = st.text_area(
    "Paste a suspicious message below:",
    height=180,
    placeholder=(
        "Example:\n"
        "URGENT! You won ₹50,000. "
        "Click this link immediately to claim your prize."
    )
)


# -----------------------------------
# ANALYZE
# -----------------------------------

if st.button(
    "🚨 Analyze Message",
    use_container_width=True
):

    if not message.strip():

        st.warning(
            "Please enter a message."
        )

    else:

        result = analyze_message(message)

        # Save result
        st.session_state.history.append({

            "Message": message,

            "Prediction": result["prediction"],

            "Risk": result["risk"],

            "Scam Probability":
                round(
                    result["scam_probability"],
                    2
                )
        })


        st.divider()


        # -----------------------------------
        # RESULT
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
        # METRICS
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
        # SUSPICIOUS PATTERNS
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
        # LINKS
        # -----------------------------------

        st.subheader(
            "🔗 Links Detected"
        )

        if result["links"]:

            for link in result["links"]:

                st.write(link)

        else:

            st.write(
                "No links detected."
            )


        # -----------------------------------
        # RECOMMENDATION
        # -----------------------------------

        st.subheader(
            "🛡️ Safety Recommendation"
        )


        if result["risk"] == "HIGH":

            st.error(
                """
                ⚠️ HIGH RISK

                Do not click links.

                Do not send money.

                Do not provide OTP, PIN,
                password, CVV or bank details.

                Verify the sender using
                an official source.
                """
            )


        elif result["risk"] == "MEDIUM":

            st.warning(
                """
                ⚠️ MEDIUM RISK

                Be careful.

                Verify the sender independently
                before taking any action.
                """
            )


        else:

            st.success(
                """
                🟢 LOW RISK

                No strong scam indicators
                were detected.

                Still verify unexpected requests.
                """
            )


# -----------------------------------
# HISTORY
# -----------------------------------

st.divider()

st.header(
    "📊 Analysis History"
)


if st.session_state.history:

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )


    if st.button(
        "🗑️ Clear History"
    ):

        st.session_state.history = []

        st.rerun()

else:

    st.info(
        "No messages analyzed yet."
    )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "ScamShield AI • Machine Learning Project"
)