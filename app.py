
import streamlit as st
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
from io import BytesIO
from datetime import datetime

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Proposify | Freelancer Studio",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= PROFESSIONAL CSS =================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 5%, rgba(102, 77, 255, 0.18), transparent 35%),
        radial-gradient(ellipse at 90% 15%, rgba(0, 190, 255, 0.13), transparent 35%),
        linear-gradient(135deg, #080e20 0%, #101a35 50%, #111827 100%);
    color: #f8fafc;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: linear-gradient(120deg, #312e81, #4f46e5, #7c3aed);
    padding: 42px 35px;
    border-radius: 22px;
    margin-bottom: 28px;
    box-shadow: 0 15px 45px rgba(79, 70, 229, 0.22);
    border: 1px solid rgba(255,255,255,0.13);
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.2);
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 12px;
    letter-spacing: 1px;
    color: #e0e7ff;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    color: white;
    margin: 18px 0 10px 0;
}

.hero p {
    color: #e0e7ff;
    font-size: 15px;
    margin-bottom: 0;
}

.section-heading {
    color: #f8fafc;
    font-size: 22px;
    font-weight: 750;
    margin: 15px 0 5px 0;
}

.section-sub {
    color: #94a3b8;
    font-size: 13px;
    margin-bottom: 20px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(20, 31, 56, 0.82);
    border: 1px solid rgba(148, 163, 184, 0.19);
    border-radius: 17px;
    padding: 17px;
    box-shadow: 0 10px 35px rgba(0,0,0,0.12);
}

label, .stTextInput label, .stTextArea label {
    color: #dbeafe !important;
    font-weight: 600 !important;
}

input, textarea {
    background: #101b32 !important;
    color: #f8fafc !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
}

input:focus, textarea:focus {
    border-color: #818cf8 !important;
    box-shadow: 0 0 0 2px rgba(129,140,248,0.15) !important;
}

.stButton > button {
    background: linear-gradient(100deg, #6366f1, #9333ea);
    color: white;
    border: none;
    border-radius: 11px;
    padding: 12px 20px;
    font-weight: 700;
    min-height: 48px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #4f46e5, #7e22ce);
    border: 1px solid #a5b4fc;
    transform: translateY(-2px);
}

.stDownloadButton > button {
    background: linear-gradient(100deg, #059669, #0d9488);
    color: white;
    border: none;
    border-radius: 11px;
    min-height: 48px;
    font-weight: 700;
}

.stDownloadButton > button:hover {
    background: #047857;
    color: white;
}

.metric-card {
    background: linear-gradient(145deg, #182744, #172036);
    border: 1px solid #334155;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
}

.metric-card h3 {
    color: #a5b4fc;
    font-size: 25px;
    margin: 0;
}

.metric-card p {
    color: #94a3b8;
    font-size: 12px;
    margin: 7px 0 0 0;
}

.preview-card {
    background: #f8fafc;
    color: #1e293b;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #cbd5e1;
    line-height: 1.8;
}

.preview-card h3 {
    color: #312e81;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 25px 0 5px;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# ================= PROPOSAL GENERATOR =================

def generate_proposal(
    client_name,
    project_description,
    your_skills,
    your_rate,
    deadline,
    your_name
):

    skills = ", ".join(your_skills)

    return f"""Dear {client_name},

I hope this message finds you well.

My name is {your_name}, and I am excited to submit my proposal for your project.

PROJECT UNDERSTANDING

{project_description}

MY SKILLS AND EXPERTISE

My relevant skills include:
{skills}

WHY CHOOSE ME?

I am committed to delivering quality work with attention to detail, professional communication, and a focus on your project requirements.

I believe in understanding the client's needs and providing practical solutions that deliver value.

PROPOSED TERMS

Project Rate: {your_rate}
Expected Deadline: {deadline}

DELIVERY COMMITMENT

I will maintain clear communication throughout the project and ensure that the agreed requirements are addressed.

Thank you for considering my proposal. I would welcome the opportunity to discuss your project further.

Best regards,
{your_name}
"""


# ================= PDF GENERATOR =================

def create_pdf(proposal):

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)

    width, height = letter
    y = height - 60

    pdf.setTitle("Freelancer Project Proposal")

    # Header
    pdf.setFillColorRGB(0.19, 0.18, 0.51)
    pdf.rect(0, height - 105, width, 105, fill=1, stroke=0)

    pdf.setFillColorRGB(1, 1, 1)
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(50, height - 58, "PROJECT PROPOSAL")

    pdf.setFont("Helvetica", 9)
    pdf.drawString(50, height - 78, "PROFESSIONAL FREELANCER DOCUMENT")

    y = height - 140

    for paragraph in proposal.split("\n"):

        if not paragraph.strip():
            y -= 12
            continue

        is_heading = paragraph.isupper() and len(paragraph) < 50

        font = "Helvetica-Bold" if is_heading else "Helvetica"
        font_size = 10 if is_heading else 9.5

        lines = simpleSplit(
            paragraph,
            font,
            font_size,
            width - 100
        )

        for line in lines:

            if y < 55:
                pdf.showPage()
                y = height - 60

            pdf.setFont(font, font_size)

            if is_heading:
                pdf.setFillColorRGB(0.19, 0.18, 0.51)
            else:
                pdf.setFillColorRGB(0.15, 0.20, 0.29)

            pdf.drawString(50, y, line)
            y -= 15

    pdf.save()
    buffer.seek(0)

    return buffer.getvalue()


# ================= HERO SECTION =================

st.markdown("""
<div class="hero">
    <span class="hero-tag">✦ SMART FREELANCER TOOL</span>
    <h1>Proposify</h1>
    <p>
        Turn your skills into opportunities.
        Create polished, personalized freelance proposals
        in just a few clicks.
    </p>
</div>
""", unsafe_allow_html=True)


# ================= METRICS =================

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown("""
    <div class="metric-card">
        <h3>01</h3>
        <p>Enter Project Details</p>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown("""
    <div class="metric-card">
        <h3>02</h3>
        <p>Generate Proposal</p>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown("""
    <div class="metric-card">
        <h3>03</h3>
        <p>Download as PDF</p>
    </div>
    """, unsafe_allow_html=True)


# ================= INPUT SECTION =================

st.markdown('<div class="section-heading">✦ Create Your Proposal</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="section-sub">Complete the information below to prepare your professional proposal.</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:

        your_name = st.text_input(
            "Your Full Name",
            placeholder="Enter your name"
        )

        client_name = st.text_input(
            "Client Name",
            placeholder="Enter client name"
        )

        your_rate = st.text_input(
            "Project Rate",
            placeholder="Example: $100 fixed price"
        )

    with col2:

        skills_input = st.text_input(
            "Your Skills",
            placeholder="Python, SQL, Data Analysis"
        )

        deadline = st.text_input(
            "Project Deadline",
            placeholder="Example: 7 days"
        )

        project_type = st.selectbox(
            "Project Category",
            [
                "Web Development",
                "Data Analysis",
                "Machine Learning",
                "Python Programming",
                "Graphic Design",
                "Content Writing",
                "Other"
            ]
        )

    project_description = st.text_area(
        "Project Description",
        placeholder="Describe the client's requirements and what needs to be completed...",
        height=145
    )

    st.write("")

    generate = st.button(
        "✦ Generate Professional Proposal",
        use_container_width=True
    )


# ================= GENERATE ACTION =================

if generate:

    required_fields = [
        your_name.strip(),
        client_name.strip(),
        your_rate.strip(),
        deadline.strip(),
        skills_input.strip(),
        project_description.strip()
    ]

    if not all(required_fields):

        st.error("Please complete all required fields before generating.")

    else:

        skills = [
            skill.strip()
            for skill in skills_input.split(",")
            if skill.strip()
        ]

        if not skills:
            st.error("Please enter at least one valid skill.")

        else:

            proposal = generate_proposal(
                client_name,
                project_description,
                skills,
                your_rate,
                deadline,
                your_name
            )

            st.session_state["proposal"] = proposal
            st.session_state["project_type"] = project_type

            st.success("Your professional proposal has been generated!")


# ================= PROPOSAL PREVIEW =================

if "proposal" in st.session_state:

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">✦ Proposal Preview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-sub">Review your proposal before downloading.</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown("""
        <div style="text-align:center; padding:10px;">
            <span style="color:#818cf8;font-size:12px;font-weight:700;">
                PROFESSIONAL DOCUMENT
            </span>
            <h2 style="color:#e0e7ff;margin:8px 0;">
                Your Project Proposal
            </h2>
        </div>
        """, unsafe_allow_html=True)

        st.text_area(
            "Edit your proposal if required",
            key="proposal",
            height=390
        )

        pdf_data = create_pdf(st.session_state["proposal"])

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "⬇ Download Proposal PDF",
                data=pdf_data,
                file_name="Professional_Proposal.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        with col2:

            if st.button(
                "📋 Copy Proposal Text",
                use_container_width=True
            ):

                st.code(
                    st.session_state["proposal"],
                    language=None
                )

    st.caption(
        "Category: " + st.session_state.get("project_type", "General")
    )


# ================= FOOTER =================

st.markdown("""
<div class="footer">
    <hr>
    <p>PROPOSIFY | Freelancer Proposal Generator</p>
    <p>Built with Python and Streamlit</p>
    <p>© 2026 | Professional Proposal Creation Tool</p>
</div>
""", unsafe_allow_html=True)
