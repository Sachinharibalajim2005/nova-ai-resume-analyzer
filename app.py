import streamlit as st
import pdfplumber
import re
import html
import time

st.set_page_config(
    page_title="NOVA AI | Resume Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

* {font-family:Inter,sans-serif;}

.stApp {
    background:
    radial-gradient(ellipse at 10% 0%,rgba(124,58,237,.20),transparent 35%),
    radial-gradient(ellipse at 90% 5%,rgba(14,165,233,.15),transparent 30%),
    #070911;
    color:#f8fafc;
}

.block-container {max-width:1400px;padding-top:2rem;}

header[data-testid="stHeader"] {background:transparent;}
#MainMenu,footer {visibility:hidden;}

h1,h2,h3 {color:#f8fafc!important;}
p,li {color:#c0cce0!important;line-height:1.8;}

.navbar {
    display:flex;
    justify-content:space-between;
    align-items:center;
    background:rgba(15,23,42,.85);
    border:1px solid #26344f;
    border-radius:18px;
    padding:18px 24px;
    margin-bottom:45px;
}

.brand {
    font-family:'Space Grotesk',sans-serif;
    font-size:25px;
    font-weight:800;
    color:white;
}

.brand span {color:#a78bfa;}

.status {
    background:#102b24;
    border:1px solid #23634a;
    color:#6ee7b7;
    padding:8px 15px;
    border-radius:25px;
    font-size:12px;
}

.hero-title {
    font-family:'Space Grotesk',sans-serif;
    font-size:clamp(40px,6vw,75px);
    font-weight:800;
    line-height:1.1;
    letter-spacing:-2px;
    background:linear-gradient(100deg,#fff,#c4b5fd,#67e8f9);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.hero-desc {
    color:#a7b5cc;
    font-size:17px;
    max-width:650px;
    line-height:1.9;
    margin-top:25px;
}

.hero-panel {
    min-height:320px;
    display:flex;
    justify-content:center;
    align-items:center;
    border-radius:25px;
    border:1px solid #293752;
    background:
    radial-gradient(circle,rgba(124,58,237,.25),transparent 65%),
    linear-gradient(145deg,#131d32,#0b1020);
    position:relative;
    overflow:hidden;
}

.orbit {
    width:220px;
    height:220px;
    border:1px solid #65519c;
    border-radius:50%;
    position:absolute;
    animation:spin 20s linear infinite;
}

.orbit2 {
    width:165px;
    height:165px;
    border:1px dashed #3b7c9b;
    border-radius:50%;
    position:absolute;
    animation:spin 15s linear infinite reverse;
}

.core {
    width:100px;
    height:100px;
    display:flex;
    justify-content:center;
    align-items:center;
    border-radius:28px;
    font-size:45px;
    background:linear-gradient(135deg,#8b5cf6,#2563eb);
    box-shadow:0 0 65px #6638b8;
    animation:float 4s ease-in-out infinite;
}

@keyframes spin {to{transform:rotate(360deg);}}
@keyframes float {50%{transform:translateY(-15px);}}
@keyframes fade {from{opacity:0;transform:translateY(15px);}to{opacity:1;transform:translateY(0);}}

.section-label {
    color:#a78bfa;
    font-size:11px;
    font-weight:800;
    letter-spacing:3px;
}

.section-title {
    font-family:'Space Grotesk',sans-serif;
    font-size:32px;
    font-weight:800;
    color:#fff;
    margin:10px 0;
}

.panel {
    background:linear-gradient(145deg,#131d30,#0c1220);
    border:1px solid #293752;
    border-radius:22px;
    padding:27px;
    margin-bottom:22px;
    animation:fade .7s ease;
}

.feature {
    background:linear-gradient(145deg,#151f35,#0c1220);
    border:1px solid #293752;
    border-radius:20px;
    padding:25px;
    min-height:215px;
    transition:.3s;
}

.feature:hover {
    transform:translateY(-6px);
    border-color:#8b5cf6;
    box-shadow:0 15px 40px #0004;
}

.feature-icon {
    font-size:30px;
    margin-bottom:20px;
}

.feature-title {
    color:white;
    font-weight:800;
    font-size:18px;
    margin-bottom:12px;
}

.feature-desc {
    color:#a7b5cc;
    font-size:13px;
    line-height:1.8;
}

.metric {
    background:linear-gradient(145deg,#172139,#101625);
    border:1px solid #2b3b5b;
    border-radius:18px;
    padding:23px;
    min-height:140px;
    margin-bottom:15px;
    transition:.3s;
}

.metric:hover {transform:translateY(-4px);border-color:#8b5cf6;}

.metric-label {
    color:#a7b5cc;
    font-size:11px;
    letter-spacing:1px;
}

.metric-value {
    color:white;
    font-family:'Space Grotesk',sans-serif;
    font-size:34px;
    font-weight:800;
    margin-top:12px;
}

.metric-note {color:#a7b5cc;font-size:11px;margin-top:5px;}

.score-panel {
    background:radial-gradient(circle at center,#28204d,#101625 70%);
    border:1px solid #344060;
    border-radius:24px;
    padding:30px;
    text-align:center;
}

.score-ring {
    width:210px;
    height:210px;
    border-radius:50%;
    background:conic-gradient(#8b5cf6 var(--score),#263249 0deg);
    display:flex;
    align-items:center;
    justify-content:center;
    margin:25px auto;
    box-shadow:0 0 35px #8b5cf633;
}

.score-center {
    width:170px;
    height:170px;
    border-radius:50%;
    background:#101625;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
}

.score-number {
    font-size:53px;
    font-family:'Space Grotesk',sans-serif;
    font-weight:800;
    color:white;
}

.score-caption {color:#a7b5cc;font-size:11px;letter-spacing:2px;}

.tag {
    display:inline-block;
    padding:9px 14px;
    border-radius:25px;
    margin:5px;
    font-size:12px;
    background:#251d46;
    border:1px solid #5b4699;
    color:#d8c9ff;
}

.tag-missing {
    display:inline-block;
    padding:9px 14px;
    border-radius:25px;
    margin:5px;
    font-size:12px;
    background:#302719;
    border:1px solid #8a652e;
    color:#fde68a;
}

.good {
    background:#102a25;
    border:1px solid #267257;
    border-radius:12px;
    padding:14px;
    margin:10px 0;
    color:#a7f3d0;
}

.warning {
    background:#302719;
    border:1px solid #8a652e;
    border-radius:12px;
    padding:14px;
    margin:10px 0;
    color:#fde68a;
}

.stTextInput input,.stTextArea textarea {
    background:#f8fafc!important;
    color:#111827!important;
    border-radius:12px!important;
}

.stTextInput input::placeholder,.stTextArea textarea::placeholder {
    color:#64748b!important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background:#f8fafc!important;
    border-radius:12px!important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color:#111827!important;
}

[data-testid="stFileUploader"] {
    background:#11192a!important;
    border:1px dashed #8171c9!important;
    border-radius:18px!important;
    padding:15px!important;
}

[data-testid="stFileUploader"] section {background:#11192a!important;}
[data-testid="stFileUploader"] span {color:#dce5ff!important;}

.stButton button,.stDownloadButton button {
    background:linear-gradient(100deg,#7c3aed,#4f46e5,#2563eb)!important;
    color:white!important;
    border:none!important;
    border-radius:12px!important;
    font-weight:800!important;
    padding:14px!important;
    transition:.3s;
}

.stButton button:hover,.stDownloadButton button:hover {
    box-shadow:0 0 30px #7c3aed77;
    transform:translateY(-2px);
}

.footer {
    text-align:center;
    border-top:1px solid #26344f;
    padding:35px;
    margin-top:50px;
    color:#8190a8;
    font-size:12px;
}

@media(max-width:768px) {
    .hero-title {font-size:42px;}
    .panel {padding:18px;}
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="navbar">
    <div class="brand">✦ NOVA <span>AI</span></div>
    <div class="status">● SYSTEM ONLINE</div>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.4,1])

with left:
    st.markdown("""
    <div style="padding:35px 0;">
        <div class="section-label">NEXT-GENERATION CAREER INTELLIGENCE</div>
        <div class="hero-title">
            Unlock Your<br>Career Potential.
        </div>
        <div class="hero-desc">
            Transform your resume into a career advantage.
            Discover skill gaps, evaluate keyword alignment,
            and get a smarter roadmap to your next opportunity.
        </div>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="hero-panel">
        <div class="orbit"></div>
        <div class="orbit2"></div>
        <div class="core">✦</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="margin:45px 0 20px;">
    <div class="section-label">INTELLIGENCE ENGINE</div>
    <div class="section-title">Your career. Upgraded.</div>
</div>
""", unsafe_allow_html=True)

c1,c2,c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="feature">
        <div class="feature-icon">🎯</div>
        <div class="feature-title">Career Match Intelligence</div>
        <div class="feature-desc">Compare your resume with target roles and job descriptions to identify keyword alignment.</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="feature">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">Skill Recognition</div>
        <div class="feature-desc">Identify technical and professional skills mentioned in your resume.</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="feature">
        <div class="feature-icon">🚀</div>
        <div class="feature-title">Resume Optimization</div>
        <div class="feature-desc">Discover structural gaps and get practical suggestions to improve your resume.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="margin:45px 0 20px;">
    <div class="section-label">ANALYSIS WORKSPACE</div>
    <div class="section-title">Build your career advantage.</div>
    <p>Configure your target role and upload your resume.</p>
</div>
""", unsafe_allow_html=True)

with st.container(border=True):

    st.markdown("""
    <div class="panel">
        <div class="section-title">⚙️ Analysis Configuration</div>
        <p>Choose your career profile to personalize your analysis.</p>
    </div>
    """, unsafe_allow_html=True)

    role = st.selectbox(
        "Target Career Role",
        [
            "Software Developer",
            "Data Analyst",
            "AI / Machine Learning Engineer",
            "Web Developer",
            "Cybersecurity Analyst",
            "Embedded Systems Engineer",
            "Electrical Engineer",
            "Biomedical Engineer",
            "Product Manager",
            "UI / UX Designer",
            "Other"
        ]
    )

    mode = st.selectbox(
        "Analysis Mode",
        ["Career Profile Analysis","Job Description Matching"]
    )

    job_description = st.text_area(
        "Job Description",
        placeholder="Paste the target job description here...",
        height=130
    )

    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

    analyze = st.button(
        "✦ LAUNCH RESUME ANALYSIS",
        use_container_width=True
    )

def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n"
    return re.sub(r"\s+"," ",text).strip()

def extract_skills(text):
    skills = [
        "Python","Java","C","C++","JavaScript","HTML","CSS",
        "SQL","Excel","Power BI","Tableau","Machine Learning",
        "Deep Learning","Artificial Intelligence","Data Analysis",
        "Data Visualization","Pandas","NumPy","TensorFlow",
        "PyTorch","Streamlit","React","Node.js","Git","GitHub",
        "Linux","AWS","Azure","Docker","Communication","Leadership",
        "Problem Solving","Teamwork","Embedded Systems","Arduino",
        "MATLAB","VLSI","PCB Design","Microcontrollers",
        "Biomedical","Signal Processing","Networking",
        "Cybersecurity","Figma","UI/UX","Project Management"
    ]
    return [s for s in skills if s.lower() in text.lower()]

def role_keywords(role):
    profiles = {
        "Software Developer":["Python","Java","C++","SQL","Git","Problem Solving","Projects"],
        "Data Analyst":["Python","SQL","Excel","Power BI","Data Analysis","Data Visualization"],
        "AI / Machine Learning Engineer":["Python","Machine Learning","Deep Learning","TensorFlow","PyTorch"],
        "Web Developer":["HTML","CSS","JavaScript","React","Node.js","Git"],
        "Cybersecurity Analyst":["Cybersecurity","Networking","Linux","Python","Security"],
        "Embedded Systems Engineer":["C","C++","Embedded Systems","Arduino","Microcontrollers"],
        "Electrical Engineer":["MATLAB","PCB Design","VLSI","Microcontrollers"],
        "Biomedical Engineer":["Biomedical","Signal Processing","MATLAB","Python","Research"],
        "Product Manager":["Leadership","Communication","Teamwork","Project Management"],
        "UI / UX Designer":["Figma","UI/UX","Design","Projects","Portfolio"],
        "Other":["Communication","Problem Solving","Teamwork","Projects"]
    }
    return profiles.get(role,profiles["Other"])

def detect_sections(text):
    section_map = {
        "Education":["education","academic","qualification"],
        "Experience":["experience","employment","internship"],
        "Projects":["projects","project experience"],
        "Skills":["skills","technical skills"],
        "Certifications":["certification","courses"],
        "Achievements":["achievements","awards"]
    }
    lower = text.lower()
    return [s for s,terms in section_map.items() if any(t in lower for t in terms)]

def recommendations(text, skills):
    lower = text.lower()
    tips = []

    if "project" not in lower:
        tips.append("Add a Projects section with relevant academic or practical work.")

    if not any(x in lower for x in ["experience","internship","employment"]):
        tips.append("Include relevant internship or hands-on experience if available.")

    if "certification" not in lower:
        tips.append("Add relevant certifications and completed professional courses.")

    if not any(x in lower for x in ["linkedin","github","portfolio"]):
        tips.append("Consider adding a professional LinkedIn, GitHub, or portfolio link.")

    if len(skills) < 5:
        tips.append("Improve your skills section with relevant skills you can demonstrate.")

    if not any(x in lower for x in ["developed","created","designed","improved","achieved"]):
        tips.append("Use strong action verbs and measurable results in project descriptions.")

    if not tips:
        tips.append("Review formatting, clarity, and relevance to your target role.")

    return tips

if analyze:

    if uploaded_file is None:
        st.warning("Please upload your resume PDF first.")
    else:
        with st.spinner("NOVA AI is analyzing your resume..."):
            time.sleep(1)
            try:
                text = extract_text(uploaded_file)
            except Exception:
                st.error("Unable to read the PDF. Please upload a valid text-based PDF.")
                st.stop()

            if len(text) < 50:
                st.error("Not enough text was extracted. Try another text-based PDF.")
                st.stop()

            skills = extract_skills(text)
            sections = detect_sections(text)
            keywords = role_keywords(role)

            if job_description.strip():
                job_words = re.findall(
                    r"\b[a-zA-Z][a-zA-Z+#./-]{2,}\b",
                    job_description
                )
                stop = {
                    "the","and","for","with","you","your","our","are",
                    "this","that","from","will","have","has","who",
                    "what","when","where","which","their","they","into",
                    "about","such","must","can","all","any","able",
                    "not","job","role","work","team","years","year"
                }
                keywords = list(dict.fromkeys(
                    w for w in job_words if w.lower() not in stop
                ))[:30] or keywords

            matched = [k for k in keywords if k.lower() in text.lower()]
            missing = [k for k in keywords if k not in matched]
            score = round(len(matched)/len(keywords)*100) if keywords else 0

            email = bool(re.search(r"[\w.-]+@[\w.-]+\.\w+",text))
            phone = bool(re.search(r"(\+?\d[\d\s\-()]{8,}\d)",text))

            st.session_state.result = {
                "text":text,
                "skills":skills,
                "sections":sections,
                "keywords":keywords,
                "matched":matched,
                "missing":missing,
                "score":score,
                "tips":recommendations(text,skills),
                "email":email,
                "phone":phone,
                "words":len(text.split()),
                "role":role
            }

if "result" in st.session_state:

    d = st.session_state.result

    st.markdown("---")

    st.markdown("""
    <div class="section-label">ANALYSIS COMPLETE</div>
    <div class="hero-title">Your Career Intelligence.</div>
    <p>Explore your resume insights and discover opportunities to improve.</p>
    """, unsafe_allow_html=True)

    a,b = st.columns([1,2])

    with a:
        st.markdown(f"""
        <div class="score-panel">
            <div class="section-label">RESUME KEYWORD MATCH</div>
            <div class="score-ring" style="--score:{d['score']*3.6}deg;">
                <div class="score-center">
                    <div class="score-number">{d['score']}%</div>
                    <div class="score-caption">MATCH SCORE</div>
                </div>
            </div>
            <div style="color:#c4b5fd;font-weight:800;">
                {'STRONG MATCH' if d['score']>=75 else 'MODERATE MATCH' if d['score']>=50 else 'NEEDS IMPROVEMENT'}
            </div>
            <p style="font-size:12px;">Keyword-based estimate, not an official ATS score.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        x,y = st.columns(2)

        with x:
            st.markdown(f"""
            <div class="metric">
                <div class="metric-label">🧠 DETECTED SKILLS</div>
                <div class="metric-value">{len(d['skills'])}</div>
                <div class="metric-note">Recognized skills</div>
            </div>
            """, unsafe_allow_html=True)

        with y:
            st.markdown(f"""
            <div class="metric">
                <div class="metric-label">📄 WORD COUNT</div>
                <div class="metric-value">{d['words']}</div>
                <div class="metric-note">Extracted resume words</div>
            </div>
            """, unsafe_allow_html=True)

        x,y = st.columns(2)

        with x:
            st.markdown(f"""
            <div class="metric">
                <div class="metric-label">🧩 SECTIONS FOUND</div>
                <div class="metric-value">{len(d['sections'])}</div>
                <div class="metric-note">Resume structure indicators</div>
            </div>
            """, unsafe_allow_html=True)

        with y:
            st.markdown(f"""
            <div class="metric">
                <div class="metric-label">🎯 TARGET ROLE</div>
                <div class="metric-value" style="font-size:20px;">{html.escape(d['role'])}</div>
                <div class="metric-note">Selected career profile</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">🎯 Keyword Intelligence</div>',unsafe_allow_html=True)

    c1,c2 = st.columns(2)

    with c1:
        st.markdown("### 🟢 Matched Keywords")
        if d["matched"]:
            st.markdown("".join(
                f'<span class="tag">{html.escape(k)}</span>'
                for k in d["matched"]
            ),unsafe_allow_html=True)
        else:
            st.info("No matching keywords found.")

    with c2:
        st.markdown("### 🟠 Potential Gaps")
        if d["missing"]:
            st.markdown("".join(
                f'<span class="tag-missing">{html.escape(k)}</span>'
                for k in d["missing"]
            ),unsafe_allow_html=True)
        else:
            st.success("All selected keywords were found.")

    st.markdown('<div class="section-title">🧠 Skills Intelligence</div>',unsafe_allow_html=True)

    if d["skills"]:
        st.markdown("".join(
            f'<span class="tag">{html.escape(s)}</span>'
            for s in d["skills"]
        ),unsafe_allow_html=True)
    else:
        st.warning("No recognized skills detected.")

    st.markdown('<div class="section-title">🧩 Resume Structure</div>',unsafe_allow_html=True)

    expected = ["Education","Experience","Projects","Skills","Certifications","Achievements"]

    for section in expected:
        if section in d["sections"]:
            st.markdown(f'<div class="good">✓ {section} section detected</div>',unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="warning">＋ Consider adding a {section} section if relevant</div>',unsafe_allow_html=True)

    st.markdown('<div class="section-title">📬 Contact Information</div>',unsafe_allow_html=True)

    st.markdown(
        '<div class="good">✓ Email detected</div>' if d["email"]
        else '<div class="warning">＋ Email not detected</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="good">✓ Possible phone number detected</div>' if d["phone"]
        else '<div class="warning">＋ Phone number not detected</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="section-title">🚀 Resume Optimization Plan</div>',unsafe_allow_html=True)

    for i,tip in enumerate(d["tips"],1):
        st.markdown(
            f'<div class="warning"><b>{i}.</b> {html.escape(tip)}</div>',
            unsafe_allow_html=True
        )

    report = f"""
NOVA AI — CAREER INTELLIGENCE REPORT

Target Career: {d['role']}
Resume Keyword Match: {d['score']}%
Word Count: {d['words']}

DETECTED SKILLS
{', '.join(d['skills']) or 'None'}

MATCHED KEYWORDS
{', '.join(d['matched']) or 'None'}

POTENTIAL KEYWORD GAPS
{', '.join(d['missing']) or 'None'}

RESUME SECTIONS
{', '.join(d['sections']) or 'None'}

RECOMMENDATIONS
{chr(10).join('- '+tip for tip in d['tips'])}

DISCLAIMER
This report uses PDF text extraction and keyword matching.
It is not an official ATS score or a guarantee of job selection.
"""

    st.markdown('<div class="section-title">📥 Export Your Report</div>',unsafe_allow_html=True)

    st.download_button(
        "⬇ DOWNLOAD FULL ANALYSIS REPORT",
        report,
        file_name="NOVA_AI_Resume_Report.txt",
        mime="text/plain",
        use_container_width=True
    )

st.markdown("""
<div class="footer">
    <div style="color:#c4b5fd;font-size:18px;font-weight:800;">✦ NOVA AI</div>
    CAREER INTELLIGENCE PLATFORM<br>
    Built with Python & Streamlit<br><br>
    Resume insights powered by text extraction and keyword analysis.
</div>
""", unsafe_allow_html=True)