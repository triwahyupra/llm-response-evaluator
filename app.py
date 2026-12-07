import pandas as pd
import streamlit as st

from scoring import (
    CRITERIA,
    build_row,
    results_text,
    validate_inputs,
)

st.set_page_config(page_title="LLM Response Evaluator", layout="wide")

st.title("LLM Response Evaluator")
st.write("A human evaluation tool for comparing AI responses.")

if "history" not in st.session_state:
    st.session_state.history = []
if "last" not in st.session_state:
    st.session_state.last = None

# ---- Inputs -------------------------------------------------------------
prompt = st.text_area("User Prompt", height=100)

col_a, col_b = st.columns(2)
with col_a:
    response_a = st.text_area("Response A", height=200)
with col_b:
    response_b = st.text_area("Response B", height=200)

# ---- Scoring ------------------------------------------------------------
st.subheader("Scores")
scores_a, scores_b = {}, {}

for criterion, description in CRITERIA.items():
    st.markdown(f"**{criterion}**: {description}")
    c1, c2 = st.columns(2)
    with c1:
        scores_a[criterion] = st.slider(
            f"Response A, {criterion}", 1, 5, 3, key=f"a_{criterion}"
        )
    with c2:
        scores_b[criterion] = st.slider(
            f"Response B, {criterion}", 1, 5, 3, key=f"b_{criterion}"
        )

notes = st.text_area("Evaluator notes (optional)")

# ---- Evaluate -----------------------------------------------------------
if st.button("Evaluate", type="primary"):
    errors = validate_inputs(prompt, response_a, response_b)
    if errors:
        for message in errors:
            st.error(message)
    else:
        row = build_row(prompt, response_a, response_b, scores_a, scores_b, notes)
        st.session_state.history.append(row)
        st.session_state.last = row

# ---- Results ------------------------------------------------------------
last = st.session_state.last
if last:
    st.divider()
    st.subheader("Results")

    m1, m2, m3 = st.columns(3)
    m1.metric("Response A average", f"{last['A_average']}/5")
    m2.metric("Response B average", f"{last['B_average']}/5")
    m3.metric("Winner", last["winner"])

    q1, q2 = st.columns(2)
    q1.metric("Response A quality", f"{last['A_quality_pct']}%")
    q2.metric("Response B quality", f"{last['B_quality_pct']}%")

    st.caption("Copy evaluation results (use the copy icon in the top-right corner):")
    st.code(results_text(last), language=None)

# ---- History + export ---------------------------------------------------
if st.session_state.history:
    st.divider()
    st.subheader("Evaluation history")
    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df, use_container_width=True)
    st.download_button(
        "Download CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="evaluations.csv",
        mime="text/csv",
    )
