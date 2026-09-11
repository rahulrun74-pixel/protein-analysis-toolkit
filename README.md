# 🧬 Protein Analysis Toolkit

An interactive and modular **bioinformatics web application** built using **Python** and **Streamlit** for preliminary protein sequence analysis from FASTA files.

🔗 **Live Demo:** https://protein-analysis-toolkit-hkntvkqxrse2vsqrlhj6bb.streamlit.app/

💻 **GitHub:** https://github.com/rahulrun74-pixel/protein-analysis-toolkit

---

## 📌 Overview

The **Protein Analysis Toolkit** is a web-based bioinformatics application designed to perform commonly used preliminary analyses of protein sequences.

Users can upload a FASTA file and obtain information about the protein's sequence characteristics, physicochemical properties, amino acid composition, hydrophobicity, and sequence motifs through an interactive dashboard.

The project follows a **modular architecture**, with separate Python modules for sequence processing, analysis, statistics, motif detection, and visualization.

---

## 🚀 Features

### 🧪 Sequence Analysis
- FASTA file upload and parsing
- Protein sequence validation
- Validation against the 20 standard amino acids
- Protein sequence length calculation

### 📊 Physicochemical Properties
- Molecular weight calculation in Daltons (Da)
- Isoelectric point (pI) calculation
- GRAVY score calculation
- Kyte-Doolittle hydrophobicity analysis
- Amino acid composition analysis

### 🔍 Motif Analysis
- N-glycosylation motif detection using the **N-X-S/T** rule
- Custom amino acid motif search
- Motif start and end position identification

### 📈 Visualization
- Amino acid composition bar chart
- Amino acid distribution pie chart
- Interactive hydrophobicity profile
- Interactive analysis tables

### 📋 Reporting
- Summary dashboard
- Amino acid composition table
- Most and least abundant amino acid identification
- CSV export of amino acid composition results

---

## 🧠 Biological Concepts

This project implements fundamental concepts from bioinformatics and computational biology, including:

- Protein sequence analysis
- Amino acid composition
- Protein physicochemical properties
- Molecular weight estimation
- Isoelectric point estimation
- Protein hydropathy
- Kyte-Doolittle hydropathy scale
- Protein sequence motifs
- N-glycosylation motifs
- Sequence-position analysis
- Biological data visualization

---

## 🏗️ Project Architecture

```text
Protein-Analysis-Toolkit/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── modules/
│   ├── fasta_reader.py
│   ├── validator.py
│   ├── composition.py
│   ├── molecular_weight.py
│   ├── isoelectric.py
│   ├── hydrophobicity.py
│   ├── motif_search.py
│   ├── statistics.py
│   └── visualization.py
│
└── sample_data/
    └── insulin.fasta
Workflow
FASTA Input
     ↓
Sequence Parsing
     ↓
Sequence Validation
     ↓
Protein Analysis
     ├── Molecular Weight
     ├── Isoelectric Point
     ├── GRAVY
     └── Amino Acid Composition
     ↓
Motif Analysis
     ├── N-Glycosylation Motifs
     └── Custom Motifs
     ↓
Visualization
     ↓
Results & CSV Export
🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
Streamlit	Web application framework
Biopython	Protein sequence analysis
Pandas	Data processing
NumPy	Numerical operations
Plotly	Interactive visualization
Matplotlib	Visualization support
Seaborn	Visualization support
Git & GitHub	Version control and project hosting
⚙️ Installation
1. Clone the Repository
git clone https://github.com/rahulrun74-pixel/protein-analysis-toolkit.git
2. Navigate to the Project
cd protein-analysis-toolkit
3. Create a Virtual Environment
python -m venv venv
4. Activate the Virtual Environment
Windows PowerShell
venv\Scripts\Activate.ps1
Windows CMD
venv\Scripts\activate.bat
5. Install Dependencies
pip install -r requirements.txt
🚀 Run the Application

Start the Streamlit application:

streamlit run app.py

The application will normally be available at:

http://localhost:8501
📦 Requirements

The project uses the following major Python packages:

streamlit
biopython
pandas
numpy
matplotlib
seaborn
plotly

The complete dependency list is available in requirements.txt.

📊 Example Input

The application accepts protein sequences in FASTA format.

Example:

>Insulin
MALWMRLLPLLALLALWGPDPAAAFVNQHLCGSHLVEALYLVCGERGFFYTPKA

After uploading the FASTA file, the application performs the available protein sequence analyses and displays the results through the dashboard.

🧪 Example Workflow
1. Upload FASTA file
        ↓
2. Validate protein sequence
        ↓
3. Calculate protein properties
        ↓
4. Analyze amino acid composition
        ↓
5. Calculate hydrophobicity
        ↓
6. Detect sequence motifs
        ↓
7. Generate visualizations
        ↓
8. Download analysis results
📈 Hydrophobicity Analysis

The toolkit uses the Kyte-Doolittle hydropathy scale to calculate amino acid hydrophobicity.

The application provides:

Average hydrophobicity / GRAVY score
Residue-wise hydrophobicity
Interactive hydrophobicity profile
Residue position information

For very long protein sequences, the visualization uses binning to maintain a readable interactive graph while preserving the underlying sequence calculations.

🔍 N-Glycosylation Motif Detection

The toolkit identifies potential N-glycosylation motifs using the standard:

N-X-S/T

where:

N = Asparagine
X = Any amino acid except Proline
S/T = Serine or Threonine

The application reports:

Motif sequence
Start position
End position
Total number of detected motifs
📥 Export Results

Amino acid composition results can be downloaded as a CSV file.

This allows users to:

Perform additional analysis
Open results in Excel
Store analysis results
Create custom visualizations
Use results in academic reports
🎯 Use Cases

The Protein Analysis Toolkit can be used for:

Bioinformatics coursework
Protein sequence analysis practice
Computational biology demonstrations
Academic projects
Biological data visualization
Python programming practice
Entry-level bioinformatics portfolio development
🔮 Future Improvements

Planned features include:

 BLAST integration using NCBI services
 Multiple sequence alignment
 Protein domain identification
 Signal peptide prediction
 Transmembrane region prediction
 Protein structure database integration
 AlphaFold structure linking
 Multi-FASTA batch analysis
 PDF report generation
 REST API using FastAPI
 Additional protein sequence analysis tools
⚠️ Disclaimer

This toolkit is intended for educational, academic, and research-learning purposes.

The computational results and motif predictions should be considered preliminary sequence-analysis results and should not be interpreted as experimental, clinical, or diagnostic conclusions.

👨‍💻 Author
Rahul G P

B.Tech Biotechnology Student

Interested in:

🧬 Bioinformatics
💻 Computational Biology
📊 Biological Data Analysis
🐍 Python
🔬 Protein Sequence Analysis
🌐 Project Links

🔗 Live Demo:
https://protein-analysis-toolkit-hkntvkqxrse2vsqrlhj6bb.streamlit.app/

💻 GitHub Repository:
https://github.com/rahulrun74-pixel/protein-analysis-toolkit

⭐ Support

If you find this project useful for learning bioinformatics and computational biology, consider giving the repository a ⭐ on GitHub.

📌 Project Status

🟢 Active Development

The toolkit is being continuously improved with additional protein analysis features, visualization capabilities, and computational biology functionality.
