# Protein Analysis Toolkit Architecture

## Overview
This toolkit performs basic protein and DNA sequence analysis using modular Python components and a Streamlit UI.

## Pipeline
FASTA Input → Parsing → Analysis Modules → Visualization → Output

## Modules
- fasta_reader: FASTA parsing
- gc_content: GC percentage calculation
- mutation_detector: sequence comparison
- translator: DNA → Protein translation
- reverse_complement: strand computation

## UI Layer
Streamlit-based dashboard for interactive analysis.