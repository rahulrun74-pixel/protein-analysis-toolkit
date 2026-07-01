 # 🧬 Protein Analysis Toolkit

A modular, interactive bioinformatics web application built using **Python** and **Streamlit** for comprehensive protein sequence analysis from FASTA files.

This toolkit is designed for educational and research-style workflows, simulating early-stage bioinformatics pipelines used in computational biology labs.

---
For DEMO Streamlit link: https://protein-analysis-toolkit-hkntvkqxrse2vsqrlhj6bb.streamlit.app/
## 🚀 Features

### 🧪 Sequence Analysis
- FASTA file upload and parsing
- Protein sequence validation (20 standard amino acids)
- Sequence length computation

### 📊 Physicochemical Properties
- Molecular weight estimation (Daltons)
- Isoelectric point (pI) calculation
- Hydrophobicity analysis (GRAVY score)
- Amino acid composition profiling

### 🔍 Motif Analysis
- N-glycosylation motif detection (N-X-S/T rule)
- Custom motif search functionality

### 📈 Visualization
- Amino acid composition bar chart
- Pie chart distribution
- Hydrophobicity profile plotting

### 📋 Reporting
- Interactive summary dashboard
- CSV export of amino acid composition
- Structured result visualization

---

## 🧠 Biological Concepts Implemented

- Amino acid classification and biochemical properties  
- Protein structure–function relationships  
- Hydropathy (Kyte–Doolittle scale)  
- Post-translational modification motifs  
- Isoelectric point estimation  
- Molecular weight computation of polypeptides  

---

## 🏗️ Project Architecture


Protein-Analysis-Toolkit/
│
├── app.py # Streamlit UI entry point
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── modules/ # Core bioinformatics logic
│ ├── fasta_reader.py
│ ├── validator.py
│ ├── composition.py
│ ├── molecular_weight.py
│ ├── isoelectric.py
│ ├── hydrophobicity.py
│ ├── motif_search.py
│ ├── statistics.py
│ └── visualization.py
│
├── sample_data/ # Example FASTA datasets
   └── insulin.fasta



---

## ⚙️ Installation

### 1. Clone Repository
```bash
git clone https://github.com/rahulrun74-pixel/protein-analysis-toolkit.git
cd protein-analysis-toolkit
2. Create Virtual Environment
python -m venv venv
3. Activate Environment

Windows (PowerShell):

venv\Scripts\Activate.ps1

Windows (CMD):

venv\Scripts\activate.bat 

4. Install Dependencies
pip install -r requirements.txt
🚀 Run Application
streamlit run app.py
📦 Requirements

Typical dependencies:

streamlit
biopython
pandas
numpy
matplotlib
seaborn
plotly

📊 Example Input

Upload a FASTA file like:

>Insulin
MALWMRLLPLLALLALWGPDPAAAFVNQHLCGSHLVEALYLVCGERGFFYTPKA

📌 Use Cases

Bioinformatics coursework projects
Protein sequence analysis practice
Academic demonstrations
Entry-level computational biology portfolio
Streamlit-based data visualization learning

🧪 Future Improvements

BLAST integration (NCBI API)
Protein structure prediction linking (AlphaFold API)
REST API backend (FastAPI)
Multi-sequence alignment module
Export report as PDF

👨‍💻 Author

Rahul G P
B.Tech Biotechnology Student
Focused on Bioinformatics & Computational Biology##
