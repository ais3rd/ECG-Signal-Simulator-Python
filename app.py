import io

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.set_page_config(page_title="ECG Signal Simulator", layout="wide")

st.title("ECG Signal Simulator")
st.caption(
    "Upload a PhysioNet ECG recording exported as CSV, preview the first five rows, "
    "then plot the selected signals with Matplotlib."
)

with st.sidebar:
    st.header("Settings")
    default_fs = st.number_input(
        "Sampling rate (Hz)",
        help="Used to build the time axis when the CSV has no Time column. "
        "MIT-BIH recordings are sampled at 360 Hz.",
        min_value=1.0,
        max_value=5000.0,
        value=360.0,
        step=1.0,
    )

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")


def read_csv(uploaded):
    raw = uploaded.getvalue()
    text = raw.decode("utf-8", errors="ignore")
    first_line = text.splitlines()[0] if text else ""
    header = [c.strip().strip("'\"").strip() for c in first_line.split(",")]
    data = np.genfromtxt(io.BytesIO(raw), delimiter=",", skip_header=1)
    data = np.asarray(data, dtype=float)
    if data.ndim == 1:
        if len(header) > 1:
            data = data.reshape(1, -1)
        else:
            data = data.reshape(-1, 1)
    return header, data


if uploaded_file is not None:
    try:
        header, data = read_csv(uploaded_file)

        if data.shape[1] != len(header):
            st.error(
                f"Header has {len(header)} columns but data has {data.shape[1]}. "
                "Please check the CSV."
            )
            st.stop()

        n_rows = data.shape[0]
        st.subheader("Data Preview")
        st.write(f"Showing the first 5 of {n_rows:,} rows.")
        preview = data[:5]
        table = [header] + [
            [round(float(value), 4) for value in row] for row in preview
        ]
        st.table(table)

        lower = [name.lower() for name in header]
        index_cols = set()
        time_idx = None
        for key in ("time", "timestamp"):
            if key in lower:
                time_idx = lower.index(key)
                index_cols.add(time_idx)
                break
        for key in ("sample #", "sample", "index", "samples"):
            if key in lower:
                index_cols.add(lower.index(key))

        signal_idx = [j for j in range(len(header)) if j not in index_cols]

        if time_idx is not None:
            x = data[:, time_idx]
            duration = float(x[-1] - x[0])
            info = f"{n_rows:,} samples, {duration:.2f} s"
        else:
            fs = float(default_fs)
            x = np.arange(n_rows) / fs
            duration = n_rows / fs
            info = f"{n_rows:,} samples at {fs:.0f} Hz, {duration:.2f} s"

        st.write(info)

        if not signal_idx:
            st.error("No plottable signal columns were found.")
            st.stop()

        start, end = st.slider(
            "Time range to display (seconds)",
            float(x[0]),
            float(x[-1]),
            (float(x[0]), float(min(x[0] + 10.0, x[-1]))),
        )

        signal_labels = {header[j]: j for j in signal_idx}
        chosen = st.multiselect(
            "Signals to plot",
            list(signal_labels.keys()),
            default=list(signal_labels.keys()),
        )

        if not chosen:
            st.info("Select at least one signal to plot.")
        else:
            mask = (x >= start) & (x <= end)
            fig, axes = plt.subplots(
                len(chosen),
                1,
                sharex=True,
                figsize=(12, 2.6 * len(chosen) + 1),
                squeeze=False,
            )
            axes = axes[:, 0]
            colors = plt.cm.tab10(np.linspace(0.0, 1.0, len(chosen)))
            for ax, name, color in zip(axes, chosen, colors):
                j = signal_labels[name]
                ax.plot(x[mask], data[mask, j], color=color, linewidth=0.9)
                ax.set_title(name)
                ax.set_ylabel("Amplitude")
                ax.grid(True, alpha=0.3)
            axes[-1].set_xlabel("Time (s)")
            plt.tight_layout()

            st.subheader("ECG Signals")
            st.pyplot(fig)
    except Exception as exc:
        st.error(f"An error occurred while processing the file: {exc}")
