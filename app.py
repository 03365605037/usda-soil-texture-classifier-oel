"""Streamlit interface for the educational USDA soil texture classifier."""

import csv
import io
from datetime import datetime, timezone

import matplotlib.pyplot as plt
import streamlit as st

from soil_classifier import classify_soil


st.set_page_config(
    page_title="USDA Soil Texture Classifier",
    page_icon="🌱",
    layout="centered",
)


def draw_triangle(sand: float, silt: float, clay: float):
    """Plot a ternary triangle and the sample's corresponding coordinate."""
    fig, ax = plt.subplots(figsize=(7, 6))
    triangle_x = [0, 100, 50, 0]
    triangle_y = [0, 0, 86.6, 0]
    ax.plot(triangle_x, triangle_y, color="#284b36", linewidth=2)

    for percentage in range(10, 100, 10):
        height = 0.866 * percentage

        # Constant clay: horizontal grid lines.
        ax.plot(
            [percentage / 2, 100 - percentage / 2],
            [height, height],
            color="#cbd5ce",
            linewidth=0.7,
        )

        # Constant sand and constant silt grid lines.
        remainder_height = 0.866 * (100 - percentage)
        ax.plot(
            [100 - percentage, (100 - percentage) / 2],
            [0, remainder_height],
            color="#cbd5ce",
            linewidth=0.7,
        )
        ax.plot(
            [percentage, percentage + (100 - percentage) / 2],
            [0, remainder_height],
            color="#cbd5ce",
            linewidth=0.7,
        )

    x = silt + 0.5 * clay
    y = 0.866 * clay
    ax.scatter(x, y, s=110, color="#c43d4b", edgecolor="white", linewidth=1.2, zorder=5)
    ax.annotate("Sample", (x, y), xytext=(8, 8), textcoords="offset points")

    ax.text(0, -5, "100% Sand", ha="center", va="top")
    ax.text(100, -5, "100% Silt", ha="center", va="top")
    ax.text(50, 91, "100% Clay", ha="center", va="bottom")
    ax.set_xlim(-10, 110)
    ax.set_ylim(-12, 100)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Sample position on the USDA ternary triangle")
    fig.tight_layout()
    return fig


st.title("🌱 USDA Soil Texture Classifier")
st.write(
    "Enter the sand, silt, and clay percentages from a soil particle-size "
    "analysis to estimate its USDA textural class."
)
st.info(
    "The three percentages must add up to 100%. This educational rule-based "
    "classifier may differ from the official USDA calculator at boundary cases."
)

with st.form("soil_form"):
    sand_col, silt_col, clay_col = st.columns(3)
    sand = sand_col.number_input(
        "Sand (%)", min_value=0.0, max_value=100.0, value=40.0, step=0.5
    )
    silt = silt_col.number_input(
        "Silt (%)", min_value=0.0, max_value=100.0, value=40.0, step=0.5
    )
    clay = clay_col.number_input(
        "Clay (%)", min_value=0.0, max_value=100.0, value=20.0, step=0.5
    )
    submitted = st.form_submit_button("Classify soil", type="primary")

if submitted:
    total = sand + silt + clay
    st.write(f"Total percentage: **{total:.2f}%**")
    try:
        textural_class = classify_soil(sand, silt, clay)
    except ValueError as error:
        st.error(str(error))
    else:
        st.success(f"USDA textural class: **{textural_class}**")
        chart = draw_triangle(sand, silt, clay)
        st.pyplot(chart)
        plt.close(chart)

        csv_buffer = io.StringIO()
        writer = csv.writer(csv_buffer)
        writer.writerow(["Date/time (UTC)", "Sand (%)", "Silt (%)", "Clay (%)", "Texture class"])
        writer.writerow(
            [
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
                sand,
                silt,
                clay,
                textural_class,
            ]
        )
        st.download_button(
            "Download result as CSV",
            data=csv_buffer.getvalue(),
            file_name="soil_texture_result.csv",
            mime="text/csv",
        )

st.subheader("Example samples")
st.table(
    [
        {
            "Sample": "A",
            "Sand %": 40,
            "Silt %": 40,
            "Clay %": 20,
            "Expected class": "Loam",
        },
        {
            "Sample": "B",
            "Sand %": 20,
            "Silt %": 20,
            "Clay %": 60,
            "Expected class": "Clay",
        },
        {
            "Sample": "C",
            "Sand %": 10,
            "Silt %": 85,
            "Clay %": 5,
            "Expected class": "Silt",
        },
        {
            "Sample": "D",
            "Sand %": 90,
            "Silt %": 5,
            "Clay %": 5,
            "Expected class": "Sand",
        },
    ]
)
st.caption("For boundary cases, verify the result using the official USDA-NRCS calculator.")
st.markdown(
    "[Official USDA-NRCS Soil Texture Calculator]"
    "(https://www.nrcs.usda.gov/resources/education-and-teaching-materials/soil-texture-calculator)"
)
