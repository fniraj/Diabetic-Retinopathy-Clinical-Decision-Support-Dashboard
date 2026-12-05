                                            Diabetic Retinopathy Clinical Decision Support Dashboard

## Project Overview

An interactive ophthalmology clinical decision support dashboard integrating retinal OCT imaging, structured clinical documentation, diabetic retinopathy risk scoring, and patient-specific clinical explanations within a unified Streamlit application.

## Key Features

- Interactive selection of 50 clinical cases
- Retinal OCT image visualization
- Structured patient clinical documentation
- Fundus and OCT findings
- Diabetic retinopathy risk score presentation
- Patient-specific clinical explanations
- Clinical recommendations and referral guidance
- Doctor Query interface with clinical responses

## Dataset

The project utilizes the Optical Coherence Tomography Image Database (OCTID), comprising four retinal image categories:

| Classification | Images |
|---|---:|
| Diabetic Retinopathy | 107 |
| Central Serous Retinopathy | 102 |
| Macular Hole | 102 |
| Normal | 206 |
| Total | 517 |

The current application focuses on diabetic retinopathy and incorporates 50 demonstration clinical records organized into 18 structured data fields.

## Technology Stack

- Python
- Pandas
- Pillow
- Streamlit
- CSV
- Visual Studio Code
- GitHub

## Project Architecture

OCT Image Dataset + Structured Clinical Records → Python Data Integration → Risk Score Presentation and Clinical Explanations → Interactive Streamlit Dashboard

## Installation and Execution

Clone the repository:

```bash
git clone https://github.com/fniraj/Diabetic-Retinopathy-Clinical-Decision-Support-Dashboard.git
```

Navigate to the project directory:

```bash
cd Diabetic-Retinopathy-Clinical-Decision-Support-Dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the OCTID dataset separately and place the diabetic retinopathy images inside:

```text
archive/OCTID/DR/
```

Run the application:

```bash
python -m streamlit run app.py
```

## Dataset Attribution

The retinal OCT images originate from the OCTID research database. All rights remain with the respective copyright holders.

Gholami P, Roy P, Parthasarathy MK, Lakshminarayanan V. OCTID: Optical Coherence Tomography Image Database. arXiv:1812.07056, 2018.

Research publication: https://arxiv.org/abs/1812.07056

The original OCT images are not redistributed through this repository.

## Clinical Disclaimer

This application is developed for research, educational and demonstration purposes. Clinical records are artificially generated, and OCT images are illustrative rather than verified patient-matched images. Clinical explanations and doctor query responses are template-based. The application is not a clinically validated diagnostic system.

## Developer

NIRAJ

MS Health Informatics | MS Pharmacology | Bachelor of Optometry

Interests: Clinical Informatics, Ophthalmology, Healthcare Analytics, Clinical Decision Support and Artificial Intelligence.
