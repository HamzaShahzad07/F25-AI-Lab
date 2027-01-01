"""AI Resume Matcher & ATS Score Checker (runs locally, no API keys)."""
from collections import Counter
import hashlib
import io
from pathlib import Path
import re
import unicodedata

import pymupdf as fitz
from PIL import Image
import plotly.graph_objects as go
import streamlit as st
from docx import Document
from fpdf import FPDF
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- Dictionaries ----------
# Format: "Display name|alias|alias". Add your own skills here.
TECH_SKILLS = """Python;Java;JavaScript|js;TypeScript;C++;C#;PHP;Ruby;Golang;Swift;Kotlin;
R Programming|rstudio;MATLAB;SQL;MySQL;PostgreSQL|postgres;MongoDB;Redis;Oracle;HTML|html5;CSS|css3;
React|react.js|reactjs;Angular;Vue|vue.js;Node.js|nodejs;Express.js|expressjs;Django;Flask;FastAPI;
Spring Boot;.NET|dotnet;Flutter;React Native;Android;iOS;REST API|rest apis|restful;GraphQL;Microservices;
Machine Learning|ml;Deep Learning;Natural Language Processing|nlp;Computer Vision;Generative AI|genai;
LLM|llms|large language models;Data Analysis|data analytics;Data Science;Data Visualization;Statistics;
TensorFlow;PyTorch;Keras;scikit-learn|sklearn;Pandas;NumPy;Matplotlib;OpenCV;NLTK;spaCy;Streamlit;
Power BI|powerbi;Tableau;Excel;Spark|pyspark;Hadoop;Kafka;Airflow;ETL;AWS|amazon web services;Azure;
Google Cloud|gcp;Docker;Kubernetes|k8s;Terraform;Jenkins;CI/CD;Git;GitHub;Linux;Unit Testing;
Selenium;Cybersecurity;Networking;Figma;UI/UX;SEO;Agile;Scrum;Jira;OOP|object oriented programming;
Data Structures;Algorithms;System Design;DevOps;MLOps"""
SOFT_SKILLS = """Communication;Teamwork|team player;Leadership;Problem Solving|problem-solving;
Critical Thinking;Time Management;Adaptability;Creativity;Collaboration;Attention to Detail;
Project Management;Presentation;Negotiation;Mentoring;Decision Making;Analytical Skills|analytical;
Customer Service;Organization|organizational"""

SECTIONS = {
    "Summary": ["summary", "professional summary", "profile", "objective", "career objective", "about me"],
    "Experience": ["experience", "work experience", "professional experience", "employment history",
                   "work history", "internships", "internship experience"],
    "Education": ["education", "academic background", "academic qualifications", "qualifications"],
    "Skills": ["skills", "technical skills", "core skills", "key skills", "core competencies"],
    "Projects": ["projects", "academic projects", "personal projects"],
    "Other": ["certifications", "achievements", "awards", "languages", "interests", "references"],
}

# Weak verb forms -> strong past tense
VERBS = {
    "manag": "Managed", "develop": "Developed", "creat": "Created", "build": "Built", "design": "Designed",
    "test": "Tested", "maintain": "Maintained", "analyz": "Analyzed", "writ": "Wrote", "lead": "Led",
    "support": "Supported", "implement": "Implemented", "prepar": "Prepared", "handl": "Handled",
    "organiz": "Organized", "train": "Trained", "fix": "Resolved", "improv": "Improved",
    "updat": "Updated", "coordinat": "Coordinated", "deploy": "Deployed", "mak": "Produced",
}
ACTION_VERBS = {v.lower() for v in VERBS.values()} | set(
    "achieved automated boosted collaborated contributed delivered drove engineered executed increased "
    "launched optimized reduced spearheaded streamlined established generated integrated mentored "
    "migrated researched resolved".split())
WEAK_START = re.compile(
    r"^(was |i )?(responsible for|duties included|worked on|worked with|helped( to| with| in)?|"
    r"assisted( with| in)?|involved in|participated in|tasked with|did|handled)\b\s*", re.I)
BULLET_MARK = re.compile(r"^\s*(?:[•●▪◦‣∙·*\-–»]|\d+[.)])\s*")


# ---------- Module 1: Parsing ----------
def extract_file(uploaded):
    """Return (text, image_count, page_count). Raises ValueError with a friendly message."""
    data = uploaded.getvalue()
    if not data:
        raise ValueError("The file is empty.")
    name = uploaded.name.lower()
    try:
        if name.endswith(".pdf"):
            with fitz.open(stream=data, filetype="pdf") as pdf:
                if pdf.needs_pass:
                    raise ValueError("The PDF is password protected.")
                text = "\n".join(page.get_text("text", sort=True) for page in pdf)
                return text, sum(len(p.get_images()) for p in pdf), pdf.page_count
        if name.endswith(".docx"):
            doc = Document(io.BytesIO(data))
            lines = [p.text for p in doc.paragraphs]
            for table in doc.tables:
                for row in table.rows:
                    lines += list(dict.fromkeys(c.text for c in row.cells))
            return "\n".join(lines), len(doc.inline_shapes), 1
        return data.decode("utf-8", errors="ignore"), 0, 1
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Could not read the file. It may be corrupted ({type(exc).__name__}).")


def split_sections(text):
    """Group resume lines under the standard headings."""
    found, current = {}, None
    for line in text.splitlines():
        key = re.sub(r"[^a-z ]", "", line.lower()).strip()
        heading = next((s for s, names in SECTIONS.items() if key in names), None)
        if heading:
            current = heading
            found.setdefault(current, [])
        elif current and line.strip():
            found[current].append(line.strip())
    return found


def contact_info(text):
    def first(pattern):
        match = re.search(pattern, text, re.I)
        return match.group(0).strip() if match else "Not found"

    lines = [x.strip() for x in text.splitlines() if x.strip()]
    return {
        "Name (guess)": lines[0][:60] if lines else "Not found",
        "Email": first(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
        "Phone": first(r"(?<!\w)\+?\(?\d[\d ()-]{8,16}\d"),
        "LinkedIn": first(r"linkedin\.com/in/[\w-]+"),
        "GitHub": first(r"github\.com/[\w-]+"),
    }


# ---------- Module 2: ATS audit ----------
def ats_checks(text, sections, images, pages, contact):
    checks = []
    words = len(text.split())
    for name in ["Summary", "Experience", "Education", "Skills"]:
        ok = name in sections
        checks.append((f"{name} heading", "Pass" if ok else "Fail",
                       "Found." if ok else f"Add a clear '{name}' heading."))
    level = "Fail" if words < 80 else "Warning" if words < 250 or words > 1200 else "Pass"
    checks.append(("Resume length", level, f"{words} words (aim for about 250-1200)."))
    scanned = words / max(pages, 1) < 50
    level = "Fail" if scanned else "Warning" if images else "Pass"
    checks.append(("Readable text / images", level,
                   f"{images} image(s), {pages} page(s). ATS tools may not read text inside images."))
    odd = len(re.findall(r"[^\w\s.,;:()@/&+#%'\"$!?|•\-–—’“”]", text))
    ratio = odd / max(len(text), 1)
    level = "Fail" if ratio > 0.05 else "Warning" if ratio > 0.015 else "Pass"
    checks.append(("Special characters", level, f"{ratio:.1%} unusual characters."))
    tokens = text.split()
    broken = sum(len(t) == 1 and t.isalpha() for t in tokens) / max(len(tokens), 1)
    checks.append(("Text extraction quality", "Warning" if broken > 0.12 else "Pass",
                   "Letters look split apart." if broken > 0.12 else "Words extracted normally."))
    missing = [k for k in ("Email", "Phone") if contact[k] == "Not found"]
    checks.append(("Contact details", "Warning" if missing else "Pass",
                   "Missing: " + ", ".join(missing) if missing else "Email and phone found."))
    return checks


# ---------- Module 3: Scoring ----------
def tokenize(text):
    words = re.findall(r"[a-z][a-z0-9+#.]*", text.lower())
    words = [w.rstrip(".") for w in words]
    return [w for w in words if len(w) > 1 and w not in ENGLISH_STOP_WORDS]


def match_score(resume, jd):
    try:
        matrix = TfidfVectorizer(analyzer=tokenize, sublinear_tf=True).fit_transform([resume, jd])
        return round(float(cosine_similarity(matrix[0], matrix[1])[0][0]) * 100, 1)
    except ValueError:  # no usable words
        return 0.0


# ---------- Module 4: Skill gap ----------
def find_skills(text, dictionary):
    low = re.sub(r"\s+", " ", text.lower())
    found = set()
    for entry in dictionary.replace("\n", "").split(";"):
        names = entry.split("|")
        if any(re.search(rf"(?<![a-z0-9+#]){re.escape(n.lower())}(?![a-z0-9+#])", low) for n in names):
            found.add(names[0])
    return found


def skill_gap(resume, jd):
    result = {}
    for label, dictionary in (("Technical", TECH_SKILLS), ("Soft", SOFT_SKILLS)):
        wanted, have = find_skills(jd, dictionary), find_skills(resume, dictionary)
        result[label] = (sorted(wanted & have), sorted(wanted - have))
    # Most frequent other words in the job description
    filler = set("experience work working skills ability team role job candidate looking required "
                 "requirements strong knowledge years including good preferred responsibilities".split())
    words = [w for w in tokenize(jd) if w not in filler and len(w) > 2]
    frequencies = Counter(words)
    top = sorted(frequencies, key=lambda w: (-frequencies[w], w))[:20]
    have = set(tokenize(resume))
    result["Keywords"] = ([w for w in top if w in have], [w for w in top if w not in have])
    return result


# ---------- Module 5: Bullet optimizer ----------
def rewrite(bullet):
    """Return a stronger version of a bullet without inventing facts."""
    weak = WEAK_START.match(bullet)
    rest = bullet[weak.end():] if weak else bullet
    rest = rest.strip().rstrip(".")
    first, _, tail = rest.partition(" ")
    stem = re.sub(r"(ing|ed|es|e|s)$", "", first.lower())
    verb = VERBS.get(stem) or VERBS.get(first.lower())
    helped = weak and re.search(r"help|assist|particip|involved", weak.group(0), re.I)
    if first.lower() in ACTION_VERBS:
        new = rest[0].upper() + rest[1:]
    elif verb and tail:
        new = f"Contributed to {first.lower()} {tail}" if helped else f"{verb} {tail}"
        if helped and not first.lower().endswith("ing"):
            new = f"Collaborated to {first.lower()} {tail}"
    else:
        lead = "Contributed to" if helped else "Delivered"
        new = f"{lead} {rest}"
    if not re.search(r"\d", new):
        new += " [add a real number: %, time saved, users, or volume]"
    return new + "."


def weak_bullets(text, sections):
    work = sections.get("Experience", []) + sections.get("Projects", [])
    marked = [x for x in text.splitlines() if BULLET_MARK.match(x)]
    results = []
    for line in dict.fromkeys(BULLET_MARK.sub("", x).strip() for x in work + marked):
        if len(line.split()) < 4 or "|" in line:
            continue  # skip titles and date lines
        issues = []
        if WEAK_START.match(line):
            issues.append("weak or vague opening")
        elif line.split()[0].lower() not in ACTION_VERBS:
            issues.append("no strong action verb")
        if not re.search(r"\d", line):
            issues.append("no numbers")
        if issues:
            results.append((line, ", ".join(issues), rewrite(line)))
    return results[:15]


# ---------- Module 6: Charts and PDF ----------
def gauge(score):
    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=score, number={"suffix": "%"},
        title={"text": "Resume-JD Match"},
        gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#2563eb"},
               "steps": [{"range": [0, 30], "color": "#fecaca"}, {"range": [30, 55], "color": "#fde68a"},
                         {"range": [55, 100], "color": "#bbf7d0"}]}))
    return fig.update_layout(height=320, margin=dict(t=60, b=10))


def gap_chart(gap):
    labels = list(gap)
    fig = go.Figure([
        go.Bar(name="Matched", x=labels, y=[len(gap[k][0]) for k in labels], marker_color="#16a34a"),
        go.Bar(name="Missing", x=labels, y=[len(gap[k][1]) for k in labels], marker_color="#dc2626"),
    ])
    return fig.update_layout(barmode="group", height=320, title="Matched vs Missing")


def safe(text):
    """Make text safe for the built-in (Latin-1) PDF fonts."""
    for old, new in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "•": "-"}.items():
        text = text.replace(old, new)
    text = unicodedata.normalize("NFKC", text)
    return text.encode("latin-1", "replace").decode("latin-1")


def build_pdf(score, checks, gap, bullets):
    pdf = FPDF()
    pdf.add_page()

    def write(text, size=10, style=""):
        pdf.set_font("Helvetica", style, size)
        pdf.multi_cell(0, size * 0.55, safe(text), new_x="LMARGIN", new_y="NEXT")

    write("AI Resume Matcher & ATS Report", 16, "B")
    write(f"Match score: {score}%", 13, "B")
    write("\nATS Formatting Audit", 12, "B")
    for name, status, note in checks:
        write(f"[{status}] {name}: {note}")
    write("\nSkill Gap", 12, "B")
    for group, (matched, missing) in gap.items():
        write(f"{group} matched: {', '.join(matched) or 'none'}")
        write(f"{group} missing: {', '.join(missing) or 'none'}")
    write("\nBullet Rewrite Suggestions", 12, "B")
    for old, issues, new in bullets:
        write(f"Original: {old}\nIssue: {issues}\nSuggested: {new}\n")
    if not bullets:
        write("No weak bullet points detected.")
    return bytes(pdf.output())


RESUME_STYLES = {
    "Corporate": {
        "order": ["Summary", "Experience", "Education", "Skills", "Projects", "Other", "Resume"],
        "labels": {"Summary": "Professional Summary", "Experience": "Professional Experience",
                   "Education": "Education", "Skills": "Skills", "Projects": "Projects",
                   "Other": "Additional Information", "Resume": "Resume Details"},
        "accent": (29, 78, 126), "pale": (232, 240, 248),
    },
    "Creative": {
        "order": ["Summary", "Projects", "Experience", "Skills", "Education", "Other", "Resume"],
        "labels": {"Summary": "Profile", "Experience": "Selected Experience",
                   "Education": "Education", "Skills": "Core Capabilities", "Projects": "Selected Projects",
                   "Other": "More", "Resume": "Resume Details"},
        "accent": (130, 67, 97), "pale": (249, 237, 243),
    },
    "Technical": {
        "order": ["Skills", "Projects", "Experience", "Summary", "Education", "Other", "Resume"],
        "labels": {"Summary": "Technical Profile", "Experience": "Engineering Experience",
                   "Education": "Education", "Skills": "Technical Skills", "Projects": "Selected Projects",
                   "Other": "Certifications & Additional Information", "Resume": "Resume Details"},
        "accent": (15, 118, 110), "pale": (226, 245, 242),
    },
}


def extract_embedded_images(uploaded):
    """Extract embedded PDF/DOCX images for user selection; preserve original pixels."""
    data, name, found, seen = uploaded.getvalue(), uploaded.name.lower(), [], set()

    def add_image(payload, label):
        digest = hashlib.sha256(payload).hexdigest()
        if digest in seen:
            return
        try:
            with Image.open(io.BytesIO(payload)) as image:
                image.load()
                fmt = (image.format or "").upper()
                if fmt not in {"PNG", "JPEG"}:
                    has_alpha = "A" in image.getbands()
                    image = image.convert("RGBA" if has_alpha else "RGB")
                    stream = io.BytesIO()
                    image.save(stream, format="PNG")
                    payload = stream.getvalue()
                    fmt = "PNG"
                seen.add(digest)
                found.append({"label": label, "data": payload, "format": fmt})
        except Exception:
            return

    try:
        if name.endswith(".pdf"):
            with fitz.open(stream=data, filetype="pdf") as pdf:
                seen_xrefs = set()
                for page_number, page in enumerate(pdf, start=1):
                    for image_info in page.get_images(full=True):
                        xref = image_info[0]
                        if xref in seen_xrefs:
                            continue
                        seen_xrefs.add(xref)
                        try:
                            extracted = pdf.extract_image(xref)
                            add_image(extracted["image"], f"Image {len(found) + 1} — page {page_number}")
                        except Exception:
                            continue
        elif name.endswith(".docx"):
            document = Document(io.BytesIO(data))
            parts = [document.part]
            for section in document.sections:
                parts.extend([section.header.part, section.footer.part,
                              section.first_page_header.part, section.first_page_footer.part,
                              section.even_page_header.part, section.even_page_footer.part])
            seen_parts = set()
            for part in parts:
                part_name = str(part.partname)
                if part_name in seen_parts:
                    continue
                seen_parts.add(part_name)
                for relationship in part.rels.values():
                    if not relationship.is_external and relationship.reltype.endswith("/image"):
                        add_image(relationship.target_part.blob, f"Embedded image {len(found) + 1}")
    except Exception:
        return found
    return found


def _section_heading(line):
    key = re.sub(r"[^a-z ]", "", line.lower()).strip()
    return next((section for section, names in SECTIONS.items() if key in names), None)


def resume_header_and_sections(text):
    """Keep the source header untouched and split editable resume sections."""
    lines = text.splitlines()
    first_heading = next((i for i, line in enumerate(lines) if _section_heading(line)), None)
    if first_heading is None:
        nonempty = [line.rstrip() for line in lines if line.strip()]
        header, body = nonempty[:6], nonempty[6:]
        return header, ({"Resume": body} if body else {})
    header = [line.rstrip() for line in lines[:first_heading] if line.strip()]
    return header, split_sections(text)


def optimize_resume_bullet(line):
    """Polish only clear weak lead-ins with a known verb; never add claims or metrics."""
    marker = BULLET_MARK.match(line)
    prefix = marker.group(0) if marker else ""
    content = BULLET_MARK.sub("", line).strip()
    weak = WEAK_START.match(content)
    if not weak:
        return line
    weak_phrase = weak.group(2).lower()
    # These constructions can be safely normalized when followed by a known action.
    if weak_phrase not in {"responsible for", "duties included", "worked on", "worked with", "tasked with", "did"}:
        return line
    rest = content[weak.end():].strip()
    first, separator, tail = rest.partition(" ")
    stem = re.sub(r"(ing|ed|es|e|s)$", "", first.lower())
    verb = VERBS.get(stem) or VERBS.get(first.lower())
    if not verb:
        return line
    rewritten = f"{verb} {tail}" if separator else f"{verb}"
    return f"{prefix}{rewritten}"


def build_resume_variation(text, style, confirmed_skills=()):
    """Create a style-specific section order while retaining source identity lines."""
    if style not in RESUME_STYLES:
        raise ValueError(f"Unknown resume style: {style}")
    header, source_sections = resume_header_and_sections(text)
    sections = {name: [optimize_resume_bullet(line) for line in lines]
                for name, lines in source_sections.items()}
    verified = sorted(set(confirmed_skills), key=str.casefold)
    if verified:
        sections.setdefault("Skills", []).append("Verified additional skills: " + ", ".join(verified))
    return {"style": style, "header": header, "sections": sections,
            "confirmed_skills": verified}


def build_resume_pdf(variation, photo_data=None):
    """Render one selected variation as a PDF, with the unchanged source header/photo."""
    if variation["style"] not in RESUME_STYLES:
        raise ValueError("Choose Corporate, Creative, or Technical before exporting.")
    font_dir = Path(__file__).resolve().parent / "fonts"
    regular_font = font_dir / "DejaVuSans.ttf"
    bold_font = font_dir / "DejaVuSans-Bold.ttf"
    arabic_font = font_dir / "NotoSansArabic-Regular.ttf"
    if not all(path.is_file() for path in (regular_font, bold_font, arabic_font)):
        raise FileNotFoundError("The bundled Unicode PDF fonts are missing from the project.")

    style = RESUME_STYLES[variation["style"]]

    class ResumePDF(FPDF):
        def footer(self):
            self.set_y(-12)
            self.set_font("ResumeSans", size=8)
            self.set_text_color(110, 120, 130)
            self.cell(0, 6, f"{variation['style']} resume  |  Page {self.page_no()}", align="C")

    pdf = ResumePDF(format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=17)
    pdf.add_font("ResumeSans", fname=str(regular_font))
    pdf.add_font("ResumeSans", style="B", fname=str(bold_font))
    pdf.add_font("ResumeArabic", fname=str(arabic_font))
    pdf.set_fallback_fonts(["ResumeArabic"], exact_match=False)
    pdf.set_text_shaping()
    pdf.add_page()

    # Header lines come from the source document and are deliberately not rewritten.
    header = variation["header"] or ["Resume"]
    text_width = 135 if photo_data else 180
    pdf.set_xy(15, 17)
    pdf.set_font("ResumeSans", style="B", size=19)
    pdf.set_text_color(*style["accent"])
    pdf.multi_cell(text_width, 9, header[0], new_x="LMARGIN", new_y="NEXT")
    for line in header[1:]:
        pdf.set_x(15)
        pdf.set_font("ResumeSans", size=9)
        pdf.set_text_color(45, 55, 65)
        pdf.multi_cell(text_width, 5, line, new_x="LMARGIN", new_y="NEXT")
    header_end = max(pdf.get_y(), 52 if photo_data else pdf.get_y())
    if photo_data:
        pdf.image(io.BytesIO(photo_data), x=160, y=17, w=32, h=32, keep_aspect_ratio=True)
    pdf.set_y(header_end + 3)
    pdf.set_draw_color(*style["accent"])
    pdf.set_line_width(0.8)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(5)

    labels = style["labels"]
    ordered = [name for name in style["order"] if variation["sections"].get(name)]
    ordered.extend(name for name in variation["sections"] if name not in ordered)
    for section in ordered:
        title = labels.get(section, section)
        pdf.set_font("ResumeSans", style="B", size=11)
        pdf.set_text_color(*style["accent"])
        pdf.set_fill_color(*style["pale"])
        pdf.cell(0, 7, title, fill=True, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1.5)
        for line in variation["sections"][section]:
            if not line.strip():
                continue
            marker = BULLET_MARK.match(line)
            if marker:
                body = BULLET_MARK.sub("", line).strip()
                pdf.set_x(19)
                pdf.set_font("ResumeSans", size=9.5)
                pdf.set_text_color(35, 45, 55)
                pdf.multi_cell(176, 5.2, "• " + body, new_x="LMARGIN", new_y="NEXT")
            else:
                pdf.set_x(15)
                pdf.set_font("ResumeSans", size=9.5)
                pdf.set_text_color(35, 45, 55)
                pdf.multi_cell(180, 5.2, line, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(0.5)
        pdf.ln(2)
    return bytes(pdf.output())


# ---------- User interface ----------
def main():
    st.set_page_config(page_title="AI Resume Matcher", page_icon="📄", layout="wide")
    st.markdown("""
    <style>
      .block-container {max-width: 1180px; padding-top: 2rem; padding-bottom: 3rem;}
      [data-testid="stMetric"] {background: #f8fafc; border: 1px solid #e2e8f0;
        padding: 1rem; border-radius: 12px;}
      div[data-testid="stTabs"] button {font-weight: 600;}
      div[data-testid="stAlert"] {border-radius: 10px;}
    </style>
    """, unsafe_allow_html=True)
    st.title("📄 AI Resume Matcher & ATS Score Checker")
    st.caption("A private, local NLP review of resume/JD wording, ATS readability, and skill gaps — no API key needed.")

    left, right = st.columns(2)
    resume_file = left.file_uploader("Resume (PDF or DOCX)", type=["pdf", "docx"])
    jd_file = right.file_uploader("Job description file (optional)", type=["pdf", "docx", "txt"])
    jd = right.text_area("...or paste the job description", height=180)
    st.caption("Your uploaded documents are analyzed by this app and are not sent to an external AI service.")

    if not resume_file:
        st.info("Upload a resume to begin.")
        return
    try:
        text, images, pages = extract_file(resume_file)
        if jd_file:
            jd = extract_file(jd_file)[0]  # an uploaded file takes priority
    except ValueError as err:
        st.error(str(err))
        return
    if not text.strip():
        st.error("ATS Fail: no readable text. This looks like a scanned or image-only resume. "
                 "Export it from Word or Google Docs as a text PDF.")
        return
    if len(tokenize(jd)) < 5:
        st.warning("Add a job description with at least a few meaningful words.")
        return

    sections, contact = split_sections(text), contact_info(text)
    checks = ats_checks(text, sections, images, pages, contact)
    score = match_score(text, jd)
    gap = skill_gap(text, jd)
    bullets = weak_bullets(text, sections)
    source_photos = extract_embedded_images(resume_file)

    tabs = st.tabs(["Dashboard", "ATS Check", "Skill Gap", "Bullet Optimizer", "Parsed Resume", "Resume Builder"])
    with tabs[0]:
        a, b = st.columns(2)
        a.plotly_chart(gauge(score))
        b.plotly_chart(gap_chart(gap))
        st.caption("The score is TF-IDF cosine similarity (wording overlap). It is usually lower than "
                   "commercial ATS scores, and it is not a hiring prediction.")
        try:
            st.download_button("⬇️ Download PDF Report", build_pdf(score, checks, gap, bullets),
                               "ats_report.pdf", "application/pdf")
        except Exception as exc:
            st.error(f"Could not create the PDF: {exc}")
    with tabs[1]:
        show = {"Pass": st.success, "Warning": st.warning, "Fail": st.error}
        for name, status, note in checks:
            show[status](f"{status}: {name}. {note}")
    with tabs[2]:
        for group, (matched, missing) in gap.items():
            st.subheader(group)
            a, b = st.columns(2)
            a.success("Matched: " + (", ".join(matched) or "none"))
            b.error("Missing: " + (", ".join(missing) or "none"))
        st.caption("Only add skills you really have.")
    with tabs[3]:
        if not bullets:
            st.success("No weak bullet points detected.")
        for old, issues, new in bullets:
            with st.expander(old[:90]):
                st.write("**Issues:** " + issues)
                st.text("Suggested rewrite (check that it is accurate):")
                st.code(new, language=None, wrap_lines=True)
    with tabs[4]:
        st.subheader("Contact")
        st.table(contact)
        st.subheader("Skills detected")
        st.write(", ".join(sorted(find_skills(text, TECH_SKILLS + ";" + SOFT_SKILLS))) or "None")
        for name in ("Summary", "Experience", "Education", "Skills"):
            with st.expander(name):
                st.text("\n".join(sections.get(name, [])) or "Section not found.")
        with st.expander("Raw text"):
            st.text(text)
    with tabs[5]:
        st.subheader("Build three job-targeted resume options")
        st.write("Compare Corporate, Creative, and Technical layouts, then choose one PDF to export.")
        st.caption("Your source header lines (name and contact details) are carried over unchanged. Existing facts are retained; only clear, confidently recognized weak bullet openings are polished.")

        header_lines, _ = resume_header_and_sections(text)
        with st.expander("Personal metadata carried over from the source", expanded=True):
            st.code("\n".join(header_lines) if header_lines else "No header text was detected.", language=None)
        if source_photos:
            photo_labels = [item["label"] for item in source_photos]
            selected_photo_index = st.selectbox(
                "Select your original profile photo from the embedded images",
                range(len(source_photos)), format_func=lambda index: photo_labels[index])
            selected_photo = source_photos[selected_photo_index]["data"]
            st.image(selected_photo, caption="This source image will be embedded without replacement.", width=140)
        else:
            selected_photo = None
            st.info("No embedded image was detected in this file. The PDF will preserve the text header; upload a resume containing the photo if it should appear in the export.")

        missing_skills = sorted(set(gap["Technical"][1] + gap["Soft"][1]), key=str.casefold)
        if missing_skills:
            st.markdown("**Job-description skills missing from the resume**")
            st.write(", ".join(missing_skills))
            selected_skills = st.multiselect(
                "Select missing skills you already genuinely have (for example, SEO)",
                options=missing_skills,
                help="Only selected skills that you explicitly confirm will be inserted into the Skills section.")
            skill_confirmation = st.checkbox("I confirm that every selected skill is accurate and reflects my real experience.")
            if selected_skills and not skill_confirmation:
                st.warning("These skills will not be added until you confirm they are accurate.")
            confirmed_skills = selected_skills if skill_confirmation else []
        else:
            st.success("No missing technical or soft skills from the built-in job-description skill list were detected.")
            confirmed_skills = []

        st.markdown("#### Choose a presentation style")
        style_columns = st.columns(3)
        style_columns[0].markdown("**Corporate**\n\nConventional, recruiter-friendly order.")
        style_columns[1].markdown("**Creative**\n\nProjects and selected experience get earlier emphasis.")
        style_columns[2].markdown("**Technical**\n\nSkills and projects appear first for technical roles.")
        chosen_style = st.selectbox("Resume variation to preview and export", list(RESUME_STYLES))
        variation = build_resume_variation(text, chosen_style, confirmed_skills)
        st.markdown("**Preview — section order**")
        preview_order = [RESUME_STYLES[chosen_style]["labels"].get(name, name)
                         for name in RESUME_STYLES[chosen_style]["order"]
                         if variation["sections"].get(name)]
        st.write(" → ".join(preview_order) or "No headed resume sections detected; source text is retained under Resume Details.")
        try:
            resume_pdf = build_resume_pdf(variation, selected_photo)
            st.download_button(
                f"Download {chosen_style} resume as PDF",
                resume_pdf,
                file_name=f"resume_{chosen_style.lower()}.pdf",
                mime="application/pdf",
                type="primary",
            )
        except Exception as exc:
            st.error(f"Could not generate this resume PDF: {exc}")


if __name__ == "__main__":
    main()
