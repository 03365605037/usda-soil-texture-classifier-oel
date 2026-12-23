<div align="center">

# OEL LAB REPORT

## USDA Soil Texture Classification System

### Soil Classification Using the USDA Textural Triangle

**Submitted by**  
Khizar Abbas  
Student ID: 25PWAGR0954

**Course:** Computer Programming  
**Program:** Agricultural Engineering  
**Instructor:** Engr Nazia Arfeen  
**Date:** 23 December 2026

**System project link:**  
https://github.com/03365605037/usda-soil-texture-classifier-oel

*Open the link to access the project page. The repository includes instructions
for running the app locally and deploying it online.*

</div>

---

## Abstract

This OEL project implements an educational web application for estimating soil
textural class from sand, silt, and clay percentages. The system is written in
Python with Streamlit and plots the sample on a ternary diagram. It validates
that the component percentages are in range and total 100%, then displays the
estimated USDA textural class and allows the result to be downloaded as a CSV
file.

## Objectives

- Apply conditional logic and input validation in a Python program.
- Classify soil from sand, silt, and clay proportions.
- Visualize a sample on a ternary soil-texture triangle.
- Provide a simple web interface that can run locally or be deployed online.

## Introduction

Soil texture describes the relative proportions of sand, silt, and clay-sized
mineral particles. These proportions influence properties such as water
retention, drainage, aeration, and workability. The USDA textural triangle
organizes the three fractions into textural classes. Because the percentages
are proportions of one whole sample, their total should be 100%.

## Materials and methods

**Tools:** Python 3.9 or newer, Streamlit, Matplotlib, and a web browser.

**Method:** The user enters the three percentages in the app. The Python
classifier checks that each value is between 0 and 100 and that the sum is
within 0.01 percentage point of 100. Rule-based conditions estimate one of the
USDA textural classes. A ternary coordinate is calculated as
`x = silt + clay / 2` and `y = 0.866 × clay`; the app marks that point on a
triangle and provides a CSV download.

## Procedure

1. Install the packages listed in `requirements.txt`.
2. Run `streamlit run app.py` from the project directory.
3. Enter sand, silt, and clay percentages from a particle-size analysis.
4. Select **Classify soil** and review the percentage total, class, and plot.
5. Optionally download the result as a CSV file.

## Results and discussion

The interface includes four illustrative sample inputs: 40% sand, 40% silt,
and 20% clay (Loam); 20% sand, 20% silt, and 60% clay (Clay); 10% sand, 85%
silt, and 5% clay (Silt); and 90% sand, 5% silt, and 5% clay (Sand). The sample
point is plotted within the triangle using its three component percentages.
Invalid totals produce a validation message rather than a classification.

The result is an educational rule-based estimate. Classification regions meet
at boundaries, and a simplified set of conditional rules may not reproduce
every edge case of the official USDA-NRCS calculator. Laboratory measurements
and authoritative classification tools should be used for professional
decisions.

## Conclusion

The project demonstrates a small end-to-end Python web system: data entry,
validation, rule-based classification, ternary visualization, and CSV output.
The app can be run on a laptop and the repository contains instructions for
deploying it with Streamlit Community Cloud.

## References

1. USDA Natural Resources Conservation Service, *Soil Texture Calculator*:
   https://www.nrcs.usda.gov/resources/education-and-teaching-materials/soil-texture-calculator
2. Streamlit documentation, *Get started*:
   https://docs.streamlit.io/get-started

## Project link and deployment

The link on the title page opens the public project repository. The app source
is available there; it is not yet hosted as a live public web app.
Deploying through Streamlit Community Cloud requires the repository owner to
sign in and authorize the hosting service. After deployment, replace the
repository link with the live app URL if required.
