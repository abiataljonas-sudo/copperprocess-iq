CopperProcess IQ

A Streamlit-based academic demonstrator for mineral processing operations intelligence.

Included modules

Executive Overview

Ore Intelligence & Flowsheet Advisor

Metallurgical Accounting

SX–EW Operations

Reagent & Inventory Management

Cost Intelligence

Reports & Data (CSV export)

Ore Intelligence & Flowsheet Advisor

The Ore Intelligence module accepts an ore photograph and user-entered observations and assay information.

The photograph is displayed for reference only. This version does not use a trained image-recognition model and cannot identify mineralogy from an image.

Preliminary route screening uses entered mineralogy and copper-deportment data. Equipment lists are conceptual shortlists, not equipment sizing or final engineering recommendations.

Representative sampling, validated assays, mineralogical characterisation, metallurgical testwork, engineering studies and economic evaluation are required before selecting a flowsheet or equipment.

Important safeguards

This is a non-production academic prototype. Built-in operational figures are synthetic.

Do not use this application for real operational, safety, financial or production decisions. Do not enter confidential, personal, organisational or commercially sensitive information.

Run locally

Install Python 3.10 or newer.

Open a terminal in this folder.

Run: pip install -r requirements.txt

Run: streamlit run app.py

Deployment

This application is deployed using Streamlit Community Cloud and connected to the GitHub repository copperprocess-iq.

The hosted application URL is:

https://copperprocess-iq.streamlit.app/

Commit updated application files to the connected GitHub repository to trigger deployment updates.

This is a revised demonstrator version. Obtain lecturer confirmation or approval for the revised version before conducting external evaluations.
