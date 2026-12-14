"""Streamlit dashboard for the Quantum Random Number Generator."""
import pandas as pd
import streamlit as st
from quantum_rng import generate_random_bits, generate_classical_bits
from statistics_utils import analyze_bits

st.set_page_config(page_title="Quantum Random Number Generator", page_icon="⚛️")
st.title("⚛️ Quantum Random Number Generator")
st.write("Generate random bits using Hadamard gates and measurement in a Qiskit simulator.")
st.info("Educational simulator demonstration only: this does not use physical quantum hardware or produce production cryptographic keys.")

num_bits = st.slider("Number of random bits", min_value=1, max_value=256, value=16)

if st.button("Generate quantum-simulated bits", type="primary"):
    try:
        st.session_state["bits"] = generate_random_bits(num_bits)
    except Exception as exc:
        st.error(f"Generation failed: {exc}")

if "bits" in st.session_state:
    bits = st.session_state["bits"]
    stats = analyze_bits(bits)
    st.subheader("Generated bit sequence")
    st.code(bits)
    decimal_value = int(bits, 2)
    st.metric("Decimal value", decimal_value)
    st.metric("Hexadecimal value (demonstration)", format(decimal_value, "X"))
    st.subheader("Bit distribution")
    chart = pd.DataFrame({"Count": [stats["zeros"], stats["ones"]]}, index=["0", "1"])
    st.bar_chart(chart)
    c1, c2, c3 = st.columns(3)
    c1.metric("Zeros", stats["zeros"], f'{stats["zero_percent"]:.1f}%')
    c2.metric("Ones", stats["ones"], f'{stats["one_percent"]:.1f}%')
    c3.metric("Shannon entropy", f'{stats["entropy"]:.4f}')
    st.caption("An ideally balanced binary source has entropy 1 bit per bit. Small samples can be unbalanced.")

    with st.expander("Compare with Python's classical random generator"):
        if st.button("Generate classical comparison"):
            classical = generate_classical_bits(num_bits)
            classical_stats = analyze_bits(classical)
            st.code(classical)
            st.write(f'Zeros: {classical_stats["zeros"]} | Ones: {classical_stats["ones"]} | Entropy: {classical_stats["entropy"]:.4f}')

st.divider()
st.caption("Built with Python, Qiskit, Qiskit Aer, Streamlit and Pandas.")
