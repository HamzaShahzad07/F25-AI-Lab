# AI Resume Matcher & ATS Score Checker

A local Streamlit application for comparing a resume with a job description. It extracts text from PDF and DOCX files, estimates wording similarity, checks common ATS formatting signals, identifies listed skills and missing keywords, suggests stronger resume bullets, and exports both an ATS report and a selected resume variation as PDF.

The app does not use an external AI API. Its match score is TF-IDF cosine similarity, not a hiring prediction or a guarantee of how a particular ATS will score a resume. Review all suggested bullet rewrites and only use statements that are accurate.

## Requirements

- Python 3.10 or newer
- Dependencies listed in `requirements.txt`

## Run on Windows

1. Extract the project folder.
2. Open Command Prompt or PowerShell in that folder.
3. Create and activate an environment, then install packages:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Start the app:

   ```powershell
   streamlit run app.py
   ```

5. Open the local address printed in the terminal (usually `http://localhost:8501`).

## Run on macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Upload a PDF or DOCX resume, then upload or paste a job description. The dashboard contains the match estimate and report download; other tabs show the ATS audit, skill gaps, bullet suggestions, and extracted resume text.

In **Resume Builder**, compare the Corporate, Creative, and Technical layouts, choose a source-embedded image when there is more than one, and download the selected layout as a PDF. The source header lines are carried over unchanged. Missing job-description skills are shown as gaps; a skill is added to the resume only when you select it and confirm it is genuinely yours. Bullet polishing is intentionally conservative and does not invent numbers or accomplishments.

## Run the tests

With the virtual environment activated, run:

```bash
python -m unittest -v test_app
```

## Notes

- Text-based PDF and DOCX files are supported. Image-only/scanned PDFs may need OCR before analysis.
- Text extraction and match quality can vary with columns, tables, fonts, and unusual document layouts.
- Resume PDFs use the bundled Unicode fonts (including Arabic-script fallback) in `fonts/`; associated license notices are in `fonts/LICENSES.txt`. The ATS-analysis report still uses built-in Latin-1 fonts, so some non-Latin characters in that separate report may be replaced.
- Uploaded files are limited to 20 MB by the included Streamlit configuration.
