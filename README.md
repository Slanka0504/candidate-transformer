# Candidate Transformer

A modular Python data pipeline designed to parse, normalize, and merge candidate profiles from disparate sources (Resume PDFs and ATS JSON files). The system applies automated data cleansing, identity resolution, and validation to output a unified, canonical candidate profile.

---

## Pipeline Architecture

The system orchestrates data flow through the following sequential stages:

1. **Parsing (`parsers/`)**: Extracts raw text and structural attributes from `resume.pdf` and `ats.json`.
2. **Normalization (`services/normalizer.py`)**: Cleans and standardizes raw data fields (e.g., formats phone numbers to a canonical `+91XXXXXXXXXX` standard, deduplicates skills).
3. **Identity Resolution (`services/identity.py`)**: Evaluates a confidence score based on matching names, emails, and phone numbers to determine if the profiles belong to the same candidate.
4. **Merging & Projection (`services/projector.py`)**: Merges data sources based on defined provenance rules and exports the final object into a validated canonical schema.

---

## Getting Started

### Prerequisites
* Python 3.x

### Directory Structure
```text
.
├── input/
│   ├── resume.pdf
│   └── ats.json
├── parsers/
│   ├── __init__.py
│   ├── ats_parser.py
│   └── resume_parser.py
├── services/
│   ├── __init__.py
│   ├── identity.py
│   ├── normalizer.py
│   └── projector.py
├── tests/
│   ├── test_parser.py
│   └── test_pipeline.py
├── main.py
└── README.md

```

---

## Running the Project

### 1. Execute the End-to-End Pipeline

Run the main orchestrator script to process inputs and generate the final candidate profile:

```bash
python main.py

```

**Output:** Generates a unified JSON file at `output/candidate.json`.

### 2. Running Tests

Verify individual modules or the complete pipeline integration using the following commands:

* **Parser Verification:**
```bash
python -m tests.test_parser

```


* **Pipeline & Identity Resolution Verification:**
```bash
python -m tests.test_pipeline

```



---

## Key Technical Implementations

### Robust Phone Normalization

Ensures disparate phone formats are reliably evaluated during identity resolution by stripping non-digit characters and standardizing country codes:

* `6xxxxxxxxx` $\rightarrow$ `+916xxxxxxxxx`
* `+91 6xxxxxxxxx` $\rightarrow$ `+916xxxxxxxxx`

### Provenance Tracking & Deduplication

Maintains data lineage by storing source indicators (`ATS`, `Resume`) alongside merged attributes while resolving duplicates across overlapping fields (e.g., technical skills).

