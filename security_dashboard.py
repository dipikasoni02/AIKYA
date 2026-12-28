
import streamlit as st

from security import (
    simulate_impersonation,
    detect_fake_reviews,
    evaluate_work
)


def render_security_dashboard():

    st.header("Security & Attack Simulation")

    st.caption(
        "Controlled tests using synthetic demo data. "
        "These checks are prototype-level, not production security."
    )

    # Test 1: Impersonation
    st.subheader("1. Agent Impersonation")

    impersonation = simulate_impersonation(
        "AG001", "OWNER999"
    )

    st.write("Attempt: AG001 claims OWNER999")
    st.write("System response:", impersonation["response"])
    st.write(
        "Result:",
        "Blocked" if impersonation["blocked"] else "Accepted"
    )

    st.divider()

    # Test 2: Fake reviews
    st.subheader("2. Fake Review Detection")

    reviews = [
        {
            "agent_id": "AG001",
            "content": "Excellent work",
            "verified": False
        },
        {
            "agent_id": "AG001",
            "content": "Excellent work",
            "verified": False
        }
    ]

    review_results = detect_fake_reviews(reviews)

    for index, result in enumerate(review_results, start=1):
        st.write(f"Review {index}: {result['agent_id']}")
        st.write(
            "Flags:",
            ", ".join(result["flags"]) if result["flags"]
            else "None"
        )
        st.write(
            "Decision:",
            "Rejected" if result["rejected"] else "Accepted"
        )

    st.divider()

    # Test 3: Bad work
    st.subheader("3. Incomplete Work Detection")

    bad_work = evaluate_work(
        {"title": "Demo Report"},
        ["title", "evidence"]
    )

    st.write("System response:", bad_work["response"])
    st.write("Missing fields:", ", ".join(bad_work["missing_fields"]))
    st.write("Reputation impact:", bad_work["reputation_impact"])

    st.divider()

    st.info(
        "These are repeatable demonstration scenarios. "
        "They do not represent attacks against real agents or users."
    )

