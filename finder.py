import streamlit as st
import pandas as pd

@st.cache_data
def load_data():
    return pd.read_excel("your_file.xlsx")

df = load_data()

st.title("🔍 Scopus Journal Search Dashboard")

st.sidebar.header("📌 Filter Options")

# ---------------------------------------------------------
# 🔎 Keyword search
# ---------------------------------------------------------
search_text = st.sidebar.text_input("Search Title / Publisher / ISSN / Anything")

# ---------------------------------------------------------
# 🎯 Search by Subject Area (ASJC)
# ---------------------------------------------------------
st.sidebar.subheader("🎯 Search by Subjects (ASJC)")

subject_columns = {
    "General": "1000 \nGeneral",
    "Agricultural & Biological Sciences": "1100\nAgricultural and Biological Sciences",
    "Arts & Humanities": "1200\nArts and Humanities",
    "Biochemistry, Genetics and Molecular Biology": "1300\nBiochemistry, Genetics and Molecular Biology",
    "Business, Management and Accounting": "1400\nBusiness, Management and Accounting",
    "Chemical Engineering": "1500\nChemical Engineering",
    "Chemistry": "1600\nChemistry",
    "Computer Science": "1700\nComputer Science",
    "Decision Sciences": "1800\nDecision Sciences",
    "Earth & Planetary Sciences": "1900\nEarth and Planetary Sciences",
    "Economics, Econometrics and Finance": "2000\nEconomics, Econometrics and Finance",
    "Energy": "2100\nEnergy",
    "Engineering": "2200\nEngineering",
    "Environmental Science": "2300\nEnvironmental Science",
    "Immunology & Microbiology": "2400\nImmunology and Microbiology",
    "Materials Science": "2500\nMaterials Science",
    "Mathematics": "2600\nMathematics",
    "Medicine": "2700\nMedicine",
    "Neuroscience": "2800\nNeuroscience",
    "Nursing": "2900\nNursing",
    "Pharmacology, Toxicology and Pharmaceutics": "3000\nPharmacology, Toxicology and Pharmaceutics",
    "Physics & Astronomy": "3100\nPhysics and Astronomy",
    "Psychology": "3200\nPsychology",
    "Social Sciences": "3300\nSocial Sciences",
    "Veterinary": "3400\nVeterinary",
    "Dentistry": "3500\nDentistry",
    "Health Professions": "3600\nHealth Professions"
}

selected_subjects = st.sidebar.multiselect(
    "Select subject areas",
    list(subject_columns.keys())
)

# ---------------------------------------------------------
# Other filters
# ---------------------------------------------------------
active_status = st.sidebar.multiselect(
    "Active or Inactive",
    sorted(df["Active or Inactive"].dropna().unique())
)

open_access = st.sidebar.multiselect(
    "Open Access Status",
    sorted(df["Open Access Status"].dropna().unique())
)

source_type = st.sidebar.multiselect(
    "Source Type",
    sorted(df["Source Type"].dropna().unique())
)

languages = st.sidebar.multiselect(
    "Article Languages (ISO Codes)",
    sorted(df["Article Language in Source (Three-Letter ISO Language Codes)"].dropna().unique())
)

# ---------------------------------------------------------
# APPLY FILTERS
# ---------------------------------------------------------
filtered_df = df.copy()

# Text search everywhere
if search_text:
    filtered_df = filtered_df[
        filtered_df.apply(lambda row: row.astype(str).str.contains(search_text, case=False).any(), axis=1)
    ]

# Subject filters
if selected_subjects:
    for subject in selected_subjects:
        col_name = subject_columns[subject]
        filtered_df = filtered_df[filtered_df[col_name].notna()]

# Other filters
if active_status:
    filtered_df = filtered_df[filtered_df["Active or Inactive"].isin(active_status)]

if open_access:
    filtered_df = filtered_df[filtered_df["Open Access Status"].isin(open_access)]

if source_type:
    filtered_df = filtered_df[filtered_df["Source Type"].isin(source_type)]

if languages:
    filtered_df = filtered_df[
        filtered_df["Article Language in Source (Three-Letter ISO Language Codes)"].isin(languages)
    ]

# ---------------------------------------------------------
# SHOW RESULTS
# ---------------------------------------------------------
st.subheader(f"📊 Results Found: {len(filtered_df)}")
st.dataframe(filtered_df, use_container_width=True)

# Download CSV
csv = filtered_df.to_csv(index=False)
st.download_button(
    "⬇ Download Filtered Results",
    csv,
    "filtered_journals.csv",
    "text/csv"
)
