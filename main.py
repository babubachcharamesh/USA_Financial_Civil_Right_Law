"""
Equal Credit Opportunity Act (ECOA) - Interactive History & Explorer
A comprehensive Streamlit webapp with unique interactive features.
"""

import streamlit as st
import pandas as pd
from datetime import date
import random

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="Equal Credit Opportunity Act (ECOA) - Interactive History & Explorer",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for theme variables and root definitions
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400;1,700&display=swap');
    
    :root {
        --gold: #D4AF37;
        --dark-gold: #AA7C11;
        --charcoal: #121212;
    }
    
    .stApp {
        background-color: #0d0f1b;
        color: #e0e0e0;
    }
    
    .main-header h1 {
        font-family: 'Playfair Display', serif !important;
        font-weight: 900;
    }
    
    .glass-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 1.5rem;
        backdrop-filter: blur(10px);
        margin-bottom: 1.5rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, rgba(22, 33, 62, 0.4), rgba(15, 12, 41, 0.6));
        border: 1px solid rgba(212, 175, 55, 0.1);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        margin-bottom: 1.5rem;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 900;
        color: #fff;
        font-family: 'Playfair Display', serif;
        margin-bottom: 0.2rem;
    }
    
    .info-box {
        background: rgba(52, 152, 219, 0.08);
        border-left: 4px solid #3498db;
        padding: 1.2rem;
        border-radius: 0 8px 8px 0;
        margin: 1.5rem 0;
    }
    
    .warning-box {
        background: rgba(231, 76, 60, 0.08);
        border-left: 4px solid #e74c3c;
        padding: 1.2rem;
        border-radius: 0 8px 8px 0;
        margin: 1.5rem 0;
    }
    
    .badge {
        display: inline-block;
        padding: 0.3em 0.8em;
        font-weight: 700;
        border-radius: 20px;
    }
    
    .badge-gold {
        background: rgba(212, 175, 55, 0.1);
        color: var(--gold);
        border: 1px solid rgba(212, 175, 55, 0.3);
    }
    
    .section-header {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin: 2.5rem 0 1.5rem 0;
    }
    
    .section-number {
        font-family: 'Playfair Display', serif;
        font-size: 2rem;
        font-weight: 900;
        color: var(--gold);
        opacity: 0.5;
    }
    
    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.5rem;
        font-weight: 700;
        color: #fff;
    }
    
    .gold-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--gold), transparent);
        margin: 3rem 0;
    }
/* Continuing from previous CSS... */

/* Data Table Styling */
.data-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    margin: 1rem 0;
    font-size: 0.95rem;
}

.data-table th {
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.2), rgba(212, 175, 55, 0.1));
    color: var(--gold);
    padding: 1rem;
    text-align: left;
    font-weight: 700;
    border-bottom: 2px solid var(--gold);
    text-transform: uppercase;
    letter-spacing: 1px;
    font-size: 0.85rem;
}

.data-table td {
    padding: 1rem;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    color: #e0e0e0;
    transition: all 0.2s ease;
}

.data-table tr:hover td {
    background: rgba(212, 175, 55, 0.05);
}

.data-table tr:nth-child(even) td {
    background: rgba(255,255,255,0.02);
}

/* Progress Steps */
.step-container {
    display: flex;
    justify-content: space-between;
    margin: 3rem 0;
    position: relative;
}

.step-container::before {
    content: '';
    position: absolute;
    top: 20px;
    left: 10%;
    right: 10%;
    height: 3px;
    background: linear-gradient(90deg, var(--gold), var(--dark-gold));
    z-index: 0;
}

.step {
    text-align: center;
    position: relative;
    z-index: 1;
    flex: 1;
}

.step-circle {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--gold), var(--dark-gold));
    color: var(--charcoal);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 900;
    margin: 0 auto 1rem;
    font-size: 1.2rem;
    box-shadow: 0 0 20px rgba(212, 175, 55, 0.3);
}

.step-label {
    color: #e0e0e0;
    font-size: 0.85rem;
    font-weight: 600;
    max-width: 120px;
    margin: 0 auto;
    line-height: 1.4;
}

/* Quiz Styles */
.quiz-option {
    background: rgba(255,255,255,0.03);
    border: 2px solid rgba(255,255,255,0.1);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    margin: 0.5rem 0;
    cursor: pointer;
    transition: all 0.3s ease;
    color: #e0e0e0;
}

.quiz-option:hover {
    border-color: var(--gold);
    background: rgba(212, 175, 55, 0.05);
}

.quiz-option.correct {
    border-color: #27ae60;
    background: rgba(39, 174, 96, 0.1);
}

.quiz-option.incorrect {
    border-color: #e74c3c;
    background: rgba(231, 76, 60, 0.1);
}

/* Flip Card Effect */
.flip-card {
    background: transparent;
    perspective: 1000px;
    height: 300px;
    margin: 1rem 0;
}

.flip-card-inner {
    position: relative;
    width: 100%;
    height: 100%;
    transition: transform 0.8s;
    transform-style: preserve-3d;
}

.flip-card:hover .flip-card-inner {
    transform: rotateY(180deg);
}

.flip-card-front, .flip-card-back {
    position: absolute;
    width: 100%;
    height: 100%;
    backface-visibility: hidden;
    border-radius: 16px;
    padding: 2rem;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.flip-card-front {
    background: linear-gradient(135deg, rgba(22, 33, 62, 0.9), rgba(15, 12, 41, 0.95));
    border: 1px solid rgba(212, 175, 55, 0.2);
}

.flip-card-back {
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.15), rgba(22, 33, 62, 0.9));
    border: 1px solid rgba(212, 175, 55, 0.4);
    transform: rotateY(180deg);
}

/* Animated Counter */
.counter {
    font-size: 3rem;
    font-weight: 900;
    color: var(--gold);
    font-family: 'Playfair Display', serif;
}

/* Case Study Box */
.case-study {
    background: linear-gradient(135deg, rgba(52, 152, 219, 0.08), rgba(52, 152, 219, 0.03));
    border: 1px solid rgba(52, 152, 219, 0.2);
    border-radius: 16px;
    padding: 2rem;
    margin: 1.5rem 0;
    position: relative;
}

.case-study::before {
    content: 'CASE STUDY';
    position: absolute;
    top: -12px;
    left: 2rem;
    background: linear-gradient(135deg, #3498db, #2980b9);
    color: white;
    padding: 0.3rem 1rem;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 1px;
}

/* Glossary Term */
.glossary-term {
    display: inline-block;
    background: rgba(212, 175, 55, 0.1);
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-radius: 8px;
    padding: 0.2rem 0.6rem;
    margin: 0.2rem;
    color: var(--gold);
    font-size: 0.9rem;
    cursor: help;
    transition: all 0.2s ease;
}

.glossary-term:hover {
    background: rgba(212, 175, 55, 0.2);
    transform: scale(1.05);
}

/* Resource Link */
.resource-link {
    display: flex;
    align-items: center;
    gap: 1rem;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 0.8rem 0;
    transition: all 0.3s ease;
    text-decoration: none;
    color: inherit;
}

.resource-link:hover {
    border-color: var(--gold);
    background: rgba(212, 175, 55, 0.05);
    transform: translateX(5px);
}

.resource-icon {
    font-size: 2rem;
    min-width: 50px;
    text-align: center;
}

.resource-content h4 {
    color: #fff;
    margin: 0 0 0.3rem 0;
    font-size: 1.1rem;
}

.resource-content p {
    color: #aaa;
    margin: 0;
    font-size: 0.9rem;
}

/* Comparison Bars */
.compare-bar-container {
    margin: 1rem 0;
}

.compare-bar-label {
    display: flex;
    justify-content: space-between;
    margin-bottom: 0.5rem;
    color: #e0e0e0;
    font-size: 0.9rem;
}

.compare-bar {
    height: 30px;
    border-radius: 15px;
    background: rgba(255,255,255,0.05);
    overflow: hidden;
    position: relative;
}

.compare-bar-fill {
    height: 100%;
    border-radius: 15px;
    transition: width 1s ease;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    padding-right: 10px;
    color: white;
    font-weight: 700;
    font-size: 0.85rem;
}

.compare-bar-before {
    background: linear-gradient(90deg, #27ae60, #2ecc71);
}

.compare-bar-after {
    background: linear-gradient(90deg, #e74c3c, #c0392b);
}

/* Interactive Map Placeholder */
.map-container {
    background: linear-gradient(135deg, rgba(22, 33, 62, 0.5), rgba(15, 12, 41, 0.7));
    border: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 16px;
    padding: 2rem;
    text-align: center;
    min-height: 300px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

/* Notification */
.notification {
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.1), rgba(212, 175, 55, 0.05));
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    display: flex;
    align-items: center;
    gap: 1rem;
}

.notification-icon {
    font-size: 1.5rem;
}

/* Tag Cloud */
.tag-cloud {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    justify-content: center;
    padding: 2rem;
}

.tag {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 20px;
    padding: 0.5rem 1rem;
    color: #ccc;
    font-size: 0.9rem;
    transition: all 0.3s ease;
}

.tag:hover {
    background: rgba(212, 175, 55, 0.1);
    border-color: var(--gold);
    color: var(--gold);
    transform: scale(1.1);
}

/* Testimonial */
.testimonial {
    background: linear-gradient(135deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01));
    border-left: 4px solid var(--gold);
    border-radius: 0 16px 16px 0;
    padding: 2rem;
    margin: 1.5rem 0;
    position: relative;
}

.testimonial-author {
    margin-top: 1rem;
    color: #D4AF37;
    font-weight: 700;
}

.testimonial-role {
    color: #aaa;
    font-size: 0.9rem;
}

/* Year Badge */
.year-badge {
    display: inline-block;
    background: linear-gradient(135deg, var(--gold), var(--dark-gold));
    color: var(--charcoal);
    padding: 0.5rem 1.5rem;
    border-radius: 30px;
    font-weight: 900;
    font-size: 1.2rem;
    font-family: 'Playfair Display', serif;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
}

/* Section Transition */
.section-transition {
    text-align: center;
    padding: 3rem 0;
    position: relative;
}

.section-transition::before,
.section-transition::after {
    content: '';
    position: absolute;
    top: 50%;
    width: 30%;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--gold));
}

.section-transition::before { left: 0; }
.section-transition::after { right: 0; background: linear-gradient(90deg, var(--gold), transparent); }

.section-transition-icon {
    font-size: 2rem;
    color: var(--gold);
    background: var(--charcoal);
    padding: 0 1rem;
    position: relative;
    z-index: 1;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA STRUCTURES (CONTINUED)
# ============================================================

QUIZ_QUESTIONS = [
    {
        "question": "Which medieval English legal doctrine erased a married woman's independent legal identity, preventing her from owning property or signing contracts?",
        "options": ["Habeas Corpus", "Coverture", "Primogeniture", "Stare Decisis"],
        "correct": 1,
        "explanation": "Coverture (femme covert = 'covered woman') was the doctrine that absorbed a married woman into her husband's legal persona. Its ghost haunted credit markets until ECOA."
    },
    {
        "question": "Which Congresswoman, without informing her colleagues, personally inserted 'sex' and 'marital status' into the ECOA draft during committee markup?",
        "options": ["Margaret Heckler", "Bella Abzug", "Lindy Boggs", "Leonor Sullivan"],
        "correct": 2,
        "explanation": "Lindy Boggs noticed the draft excluded these categories, photocopied amended versions, distributed them, and declared it was 'just an oversight.' The committee unanimously approved."
    },
    {
        "question": "What was the Senate vote on the ECOA in June 1974?",
        "options": ["282–94", "89–0", "355–1", "320–45"],
        "correct": 1,
        "explanation": "The Senate passed the amended version 89–0, demonstrating overwhelming bipartisan consensus that fair lending was not a partisan issue."
    },
    {
        "question": "Which protected characteristics were included in the ORIGINAL 1974 ECOA (before the 1976 amendments)?",
        "options": ["Race, color, religion, sex, national origin", "Sex and marital status only", "Age and public assistance income", "All seven current classes"],
        "correct": 1,
        "explanation": "The original 1974 law only prohibited discrimination based on sex and marital status. The 1976 amendments added race, color, religion, national origin, age, and public assistance."
    },
    {
        "question": "What major change did the CFPB's April 2026 final rule make to ECOA enforcement?",
        "options": ["Expanded disparate impact liability", "Eliminated disparate impact liability", "Added new protected classes", "Reduced the statute of limitations"],
        "correct": 1,
        "explanation": "The CFPB eliminated disparate impact liability entirely, meaning only intentional discrimination (disparate treatment) is actionable under federal ECOA enforcement."
    },
    {
        "question": "Under the new 2026 CFPB rule, what happens to for-profit Special Purpose Credit Programs (SPCPs)?",
        "options": ["They are expanded", "They are unchanged", "They cannot use race, color, national origin, or sex as eligibility criteria", "They are made mandatory for all lenders"],
        "correct": 2,
        "explanation": "For-profit SPCPs can no longer use race, color, national origin, or sex as eligibility criteria, and face near-impossible evidentiary burdens for other characteristics."
    },
    {
        "question": "Which law still recognizes disparate impact liability for housing-related credit, even after the 2026 ECOA rollback?",
        "options": ["The Fair Credit Reporting Act", "The Truth in Lending Act", "The Fair Housing Act", "The Community Reinvestment Act"],
        "correct": 2,
        "explanation": "The Fair Housing Act still recognizes disparate impact liability for housing-related credit, so mortgage lenders still face effects-based liability in that context."
    },
    {
        "question": "What Supreme Court decision (2024) means courts will scrutinize the CFPB's new ECOA interpretation more closely?",
        "options": ["Roe v. Wade", "Brown v. Board", "Loper Bright Enterprises v. Raimondo", "Citizens United"],
        "correct": 2,
        "explanation": "Loper Bright ended mandatory judicial deference to agency interpretations (Chevron deference), meaning courts will independently scrutinize the CFPB's statutory reading."
    }
]

GLOSSARY = {
    "Coverture": "Medieval English doctrine where a married woman's legal identity was subsumed by her husband. Could not own property, sign contracts, or control earnings.",
    "Disparate Impact": "Liability for neutral policies that disproportionately harm protected groups, even without proof of intent. ELIMINATED under ECOA by 2026 CFPB rule.",
    "Disparate Treatment": "Intentional discrimination—treating someone differently because of a protected characteristic. Remains actionable under ECOA.",
    "ECOA": "Equal Credit Opportunity Act (15 U.S.C. § 1691). Prohibits discrimination in credit transactions. Signed Oct 28, 1974; amended 1976.",
    "Regulation B": "CFPB regulation implementing ECOA. Sets specific rules for creditors regarding applications, notifications, and record-keeping.",
    "SPCP": "Special Purpose Credit Program. Program designed to meet special social needs by extending credit to groups who might not otherwise qualify. Severely restricted by 2026 rule.",
    "Section 1071": "Dodd-Frank amendment to ECOA requiring collection of small business lending data (women-owned, minority-owned). Dramatically narrowed by 2026 CFPB rule.",
    "Adverse Action": "Denial of credit, change in terms unfavorably, or termination of account. Requires specific notice under ECOA.",
    "Chevron Deference": "Former doctrine where courts deferred to agency interpretations of ambiguous statutes. Ended by Loper Bright (2024).",
    "Femme Covert": "French for 'covered woman.' Under coverture, a married woman whose legal rights were 'covered' by her husband.",
    "Redlining": "Practice of denying services (typically credit or insurance) to residents of certain areas based on racial composition.",
    "Credit Scoring": "Statistical method to assess creditworthiness using data. Accelerated by ECOA but embeds historical biases.",
    "CFPB": "Consumer Financial Protection Bureau. Created by Dodd-Frank 2010. Took over ECOA enforcement from Federal Reserve.",
    "HMDA": "Home Mortgage Disclosure Act. Requires mortgage lenders to report lending data. Analogous to Section 1071 for small business.",
    "Fair Housing Act": "1968 law prohibiting discrimination in housing. Still recognizes disparate impact for housing-related credit.",
    "Public Assistance Income": "Government benefits (welfare, Social Security, etc.). Protected under ECOA since 1976 amendments."
}

CASE_STUDIES = [
    {
        "title": "The Widow's Dilemma: Lindy Boggs's Personal Motivation",
        "year": "1972–1974",
        "protagonist": "Lindy Boggs",
        "scenario": "After her husband Hale Boggs's plane disappeared over Alaska in 1972, Lindy suddenly had to navigate financial systems designed to diminish women. She discovered that her decades as a congressional wife meant nothing in the credit markets—she had no independent credit history, despite managing household finances for years.",
        "outcome": "This personal trauma directly informed her legislative audacity. When she inserted 'sex' and 'marital status' into ECOA without committee approval, she was ensuring no other widow would face the same humiliation.",
        "lesson": "Personal experience of discrimination often drives the most effective advocacy. Boggs didn't need studies—she lived the problem."
    },
    {
        "title": "The Attorney Denied: Margaret Heckler's Mortgage Rejection",
        "year": "1957",
        "protagonist": "Margaret Heckler",
        "scenario": "In 1957, Margaret Heckler was a fully employed attorney who had inherited money. She attempted to purchase a house in her own name. Despite her income and assets, she was denied a mortgage. The lender required a male co-signer or simply refused to deal with a single professional woman.",
        "outcome": "Nearly two decades later, as a member of Congress, Heckler channeled this experience into the ECOA. She personally drafted the legislation and met with bank CEOs to overcome industry resistance.",
        "lesson": "Heckler's story demonstrates that even highly educated, high-earning women faced blanket discrimination. The problem was structural, not individual."
    },
    {
        "title": "The Algorithmic Blindspot: 2026 and AI Lending",
        "year": "2026–Future",
        "protagonist": "Future Litigants",
        "scenario": "A major fintech company deploys an AI credit model that uses zip code as a proxy for creditworthiness. The model is facially neutral—zip code is not a protected class. However, the algorithm systematically assigns lower scores to applicants from predominantly Black neighborhoods, perpetuating historic redlining through code.",
        "outcome": "Under the pre-2026 framework, regulators could challenge this as disparate impact. Under the new rule, without proof of intent to discriminate based on race, federal ECOA enforcement is powerless. State AGs or Fair Housing Act claims may be the only recourse.",
        "lesson": "The elimination of disparate impact creates a massive enforcement gap precisely when AI lending is proliferating. Intent is hidden in code; effects are visible in outcomes."
    },
    {
        "title": "The SPCP Shutdown: Denver Women's Bank",
        "year": "1978–2026",
        "protagonist": "Women's Banking Movement",
        "scenario": "The Women's Bank of Denver (1978) was founded as both a practical alternative and a symbolic statement. It used gender as an eligibility criterion for special programs designed to serve women excluded by mainstream banks. For decades, such Special Purpose Credit Programs (SPCPs) helped close gaps.",
        "outcome": "Under the 2026 CFPB rule, for-profit SPCPs cannot use sex as an eligibility criterion. The Women's Bank model—if replicated today—would be illegal under federal ECOA. Programs designed to help the very groups ECOA was created to protect are now themselves prohibited.",
        "lesson": "The rollback doesn't just fail to protect—it actively prohibits remedies that were working. The law now protects the status quo against correction."
    }
]

RESOURCES = [
    {
        "icon": "📜",
        "title": "Public Law 93-495 (1974)",
        "description": "Original ECOA text as signed by President Ford on October 28, 1974",
        "url": "https://www.govinfo.gov/content/pkg/STATUTE-88/pdf/STATUTE-88-Pg1501.pdf"
    },
    {
        "icon": "⚖️",
        "title": "15 U.S.C. § 1691 (ECOA Statute)",
        "description": "Current codified version of the Equal Credit Opportunity Act",
        "url": "https://www.law.cornell.edu/uscode/text/15/1691"
    },
    {
        "icon": "📋",
        "title": "Regulation B (12 CFR 1002)",
        "description": "CFPB regulation implementing ECOA with specific compliance requirements",
        "url": "https://www.ecfr.gov/current/title-12/chapter-X/part-1002"
    },
    {
        "icon": "🏛️",
        "title": "CFPB Fair Lending",
        "description": "Official CFPB fair lending resources and guidance",
        "url": "https://www.consumerfinance.gov/compliance/compliance-resources/other-applicable-requirements/fair-lending/"
    },
    {
        "icon": "📚",
        "title": "Federal Reserve History of ECOA",
        "description": "Historical perspective from the original ECOA enforcer (pre-2010)",
        "url": "https://www.federalreservehistory.org/essays/equal-credit-opportunity-act"
    },
    {
        "icon": "🎓",
        "title": "NCRC Fair Lending Resources",
        "description": "National Community Reinvestment Coalition advocacy and analysis",
        "url": "https://www.ncrc.org/fair-lending/"
    }
]

# ============================================================
# SIDEBAR NAVIGATION & STATS
# ============================================================
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 1.5rem;">
        <span style="font-size: 3.5rem;">⚖️</span>
        <h2 style="color: #D4AF37; font-family: 'Playfair Display', serif; margin: 0.5rem 0 0 0; font-size: 1.8rem;">ECOA Portal</h2>
        <p style="color: #666; font-size: 0.85rem; margin: 0;">50-Year Fair Lending Explorer</p>
    </div>
    """, unsafe_allow_html=True)
    
    page = st.radio(
        "Navigate",
        ["🏛️ Overview", "📊 Data Explorer", "🎓 Learning Center"],
        index=0
    )
    
    st.markdown("---")
    
    # Quick Stats
    st.markdown("""
    <div style="padding: 1rem; background: rgba(212, 175, 55, 0.1); border-radius: 12px; border: 1px solid rgba(212, 175, 55, 0.2); margin-top: 1rem;">
        <p style="color: #D4AF37; font-weight: 700; margin-bottom: 0.5rem; text-align: center; font-size: 0.8rem; letter-spacing: 1px;">PROTECTED CLASSES</p>
        <div style="display: flex; flex-wrap: wrap; gap: 0.3rem; justify-content: center;">
            <span class="badge badge-gold" style="font-size: 0.7rem;">Race</span>
            <span class="badge badge-gold" style="font-size: 0.7rem;">Color</span>
            <span class="badge badge-gold" style="font-size: 0.7rem;">Religion</span>
            <span class="badge badge-gold" style="font-size: 0.7rem;">National Origin</span>
            <span class="badge badge-gold" style="font-size: 0.7rem;">Sex</span>
            <span class="badge badge-gold" style="font-size: 0.7rem;">Marital Status</span>
            <span class="badge badge-gold" style="font-size: 0.7rem;">Age</span>
            <span class="badge badge-gold" style="font-size: 0.7rem;">Public Assistance</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Footer
    st.markdown("""
    <div style="text-align: center; padding: 0.5rem 0; color: #666; font-size: 0.8rem;">
        <p style="margin: 0 0 0.3rem 0;">Built for educational purposes</p>
        <p style="margin: 0;">Data current as of May 2026</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# OVERVIEW PAGE
# ============================================================
if page == "🏛️ Overview":
    st.markdown("""
    <div class="main-header" style="text-align: center; padding: 3rem 1rem; background: linear-gradient(135deg, rgba(22, 33, 62, 0.6), rgba(15, 12, 41, 0.8)); border-radius: 20px; border: 1px solid rgba(212, 175, 55, 0.2); margin-bottom: 2rem;">
        <h1 style="color: #D4AF37; font-family: 'Playfair Display', serif; font-size: 3rem; margin: 0 0 1rem 0;">🏛️ The Equal Credit Opportunity Act</h1>
        <h3 style="color: #e0e0e0; font-family: 'Inter', sans-serif; font-weight: 300; margin: 0;">Banning Discrimination in Credit: From 1974 to the 2026 Regulatory Shift</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">📅</div>
            <div class="metric-value">1974</div>
            <div style="color: #D4AF37; font-weight: 700; font-size: 0.9rem;">ENACTED</div>
            <p style="color: #aaa; font-size: 0.8rem; margin: 0.5rem 0 0 0;">Signed by Gerald Ford on Oct 28</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🛡️</div>
            <div class="metric-value">8</div>
            <div style="color: #D4AF37; font-weight: 700; font-size: 0.9rem;">PROTECTED CLASSES</div>
            <p style="color: #aaa; font-size: 0.8rem; margin: 0.5rem 0 0 0;">Race, Sex, Age, Marital Status, etc.</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">⚠️</div>
            <div class="metric-value">2026</div>
            <div style="color: #e74c3c; font-weight: 700; font-size: 0.9rem;">REGULATORY CRISIS</div>
            <p style="color: #aaa; font-size: 0.8rem; margin: 0.5rem 0 0 0;">CFPB rule rollbacks Disparate Impact</p>
        </div>
        """, unsafe_allow_html=True)
        
    intro_col1, intro_col2 = st.columns([3, 2])
    with intro_col1:
        st.markdown("""
        <div class="glass-card" style="height: 100%;">
            <h3 style="color: #D4AF37; font-family: 'Playfair Display', serif; margin-top: 0;">The Promise of Fair Lending</h3>
            <p style="color: #e0e0e0; line-height: 1.8; font-size: 1.05rem;">
                The <strong>Equal Credit Opportunity Act (ECOA)</strong> is a landmark civil rights statute that forms the cornerstone of American consumer finance law. 
                Before its enactment in 1974, credit markets systematically locked out women, minorities, and older Americans. Married women were routinely denied 
                credit cards in their own names, single women struggled to obtain mortgages, and lenders openly redlined minority neighborhoods.
            </p>
            <p style="color: #e0e0e0; line-height: 1.8; font-size: 1.05rem;">
                Today, ECOA protects applicants from discrimination by any creditor in any aspect of a credit transaction. However, the law faces its greatest 
                challenge in 2026: a new CFPB rule that eliminates <strong>disparate impact</strong> liability, shifting the focus solely to proving intentional bias. 
                Explore this portal to trace the act's historical journey, explore legislative data, and test your knowledge of consumer civil rights.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with intro_col2:
        st.markdown("""
        <div class="glass-card" style="height: 100%; border-left: 4px solid var(--gold);">
            <h4 style="color: #D4AF37; margin-top: 0; font-weight: 700;">💡 Did You Know?</h4>
            <div class="testimonial" style="padding: 1rem; margin: 1rem 0;">
                <p style="color: #ccc; font-style: italic; font-size: 0.95rem; margin: 0;">
                    "Coverture" was a legal doctrine where a married woman's legal identity was legally absorbed by her husband. 
                    Under coverture, she could not legally own property, sign contracts, or obtain credit in her own name. 
                    ECOA finally dismantled the financial legacy of coverture in 1974.
                </p>
            </div>
            <p style="color: #aaa; font-size: 0.85rem; line-height: 1.5; margin: 0;">
                Championed by Congresswomen like Lindy Boggs and Margaret Heckler, the passage of ECOA was one of the most successful 
                bipartisan efforts in modern legislative history.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("""
    <div class="section-header" style="margin-top: 3rem; margin-bottom: 1.5rem;">
        <div class="section-number">01</div>
        <div class="section-title">Legislative Journey & Key Eras</div>
    </div>
    """, unsafe_allow_html=True)
    
    timeline_events = [
        ("Pre-1974", "The Era of Financial Coverture", "Married women are legally unable to own assets or obtain credit cards without a husband's signature. Widows and divorcees lose their credit status instantly.", "⚖️"),
        ("1974", "Bipartisan Audacity & Passage", "Representative Lindy Boggs secretly inserts 'sex' and 'marital status' into the ECOA draft during committee markup. Gerald Ford signs it into law on October 28.", "📜"),
        ("1976", "The Scope Expands", "Congress passes the 1976 ECOA Amendments, expanding protections to cover race, color, religion, national origin, age, and recipients of public assistance.", "🏛️"),
        ("2010", "Transfer to the CFPB", "The Dodd-Frank Act transfers rule-making authority for ECOA from the Federal Reserve to the newly established Consumer Financial Protection Bureau (CFPB).", "📋"),
        ("2024", "The Judicial Shift", "The Supreme Court decides Loper Bright, ending Chevron deference. Courts no longer defer to agency statutory interpretations, exposing CFPB rules to direct judicial override.", "🏛️"),
        ("2026", "The Disparate Impact Rollback", "The CFPB issues a final rule eliminating 'disparate impact' (effects-based) liability, making only explicit 'disparate treatment' (intentional discrimination) actionable under federal law.", "⚠️")
    ]
    
    row1_cols = st.columns(3)
    row2_cols = st.columns(3)
    
    for idx, (year, title, desc, icon) in enumerate(timeline_events):
        col = row1_cols[idx] if idx < 3 else row2_cols[idx - 3]
        with col:
            st.markdown(f"""
            <div class="glass-card" style="height: 100%; border-top: 3px solid var(--gold); display: flex; flex-direction: column; justify-content: space-between; min-height: 250px;">
                <div>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                        <span class="year-badge" style="font-size: 0.9rem; padding: 0.2rem 0.8rem; box-shadow: none;">{year}</span>
                        <span style="font-size: 1.5rem;">{icon}</span>
                    </div>
                    <h4 style="color: #fff; margin: 0.5rem 0; font-size: 1.1rem;">{title}</h4>
                    <p style="color: #ccc; font-size: 0.85rem; line-height: 1.6; margin: 0;">{desc}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
    st.markdown("""
    <div class="section-header" style="margin-top: 3rem; margin-bottom: 1.5rem;">
        <div class="section-number">02</div>
        <div class="section-title">Interactive Credit Rights Simulator</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <h4 style="color: #3498db; margin-top: 0;">🎮 Experience the Eras of Credit Regulation</h4>
        <p style="color: #e0e0e0; line-height: 1.6; margin-bottom: 0;">
            Adjust the applicant profile below and select different historical and regulatory eras to see how banks and AI algorithms would treat the application under different legal standards.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    sim_col1, sim_col2 = st.columns([1, 1])
    with sim_col1:
        st.markdown("<h4 style='color: #D4AF37; margin-bottom: 1rem;'>Applicant Profile</h4>", unsafe_allow_html=True)
        gender = st.selectbox("Gender", ["Female", "Male"])
        marital_status = st.selectbox("Marital Status", ["Married", "Single", "Divorced/Widowed"])
        age = st.slider("Age", 18, 90, 28)
        income = st.number_input("Annual Income ($)", min_value=1000, value=45000, step=1000)
        credit_score = st.slider("Credit Score", 300, 850, 680)
        zip_code = st.selectbox("Applicant Neighborhood (Zip Code Proxy for Race)", ["Area A (Predominantly White)", "Area B (Predominantly Minority)"])
        
    with sim_col2:
        st.markdown("<h4 style='color: #D4AF37; margin-bottom: 1rem;'>Select Legal Era</h4>", unsafe_allow_html=True)
        era = st.radio(
            "Regulatory Environment",
            [
                "Pre-1974 (Coverture Era)",
                "1974-2026 (Active ECOA / Disparate Impact Era)",
                "Post-July 2026 (The Rollback Era)"
            ]
        )
        
        st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
        
        if era == "Pre-1974 (Coverture Era)":
            if gender == "Female" and marital_status == "Married":
                status = "DENIED"
                explanation = f"Under coverture, married women cannot contract in their own name. A husband must co-sign the credit application, and all credit/assets will be held in his name."
                status_color = "#e74c3c"
            elif gender == "Female":
                status = "DENIED"
                explanation = f"Lenders systematically refuse single, divorced, or widowed women independent credit because they lack a male legal representative."
                status_color = "#e74c3c"
            else:
                status = "APPROVED"
                explanation = f"As a male applicant with a credit score of {credit_score} and income of ${income:,}, your application is approved. No co-signer required."
                status_color = "#27ae60"
                
        elif era == "1974-2026 (Active ECOA / Disparate Impact Era)":
            if credit_score < 620:
                status = "DENIED"
                explanation = f"Application denied based on credit risk. Under ECOA, credit scores are a legitimate, non-discriminatory basis for credit decisions. Score of {credit_score} is below the 620 threshold."
                status_color = "#e74c3c"
            elif zip_code == "Area B (Predominantly Minority)":
                status = "APPROVED"
                explanation = f"Application approved. Although the credit algorithm's risk scoring model flagged the neighborhood (Zip Code) as higher risk, ECOA's <strong>disparate impact</strong> standards prevent lenders from using facially neutral criteria that have a disproportionate negative effect on minority applicants."
                status_color = "#27ae60"
            else:
                status = "APPROVED"
                explanation = f"Application approved. Under ECOA, your protected characteristics (Gender: {gender}, Marital Status: {marital_status}, Age: {age}) cannot be used as factor in creditworthiness scoring."
                status_color = "#27ae60"
                
        else:  # Post-July 2026 (The Rollback Era)
            if credit_score < 620:
                status = "DENIED"
                explanation = f"Application denied based on credit score risk ({credit_score})."
                status_color = "#e74c3c"
            elif zip_code == "Area B (Predominantly Minority)":
                status = "DENIED"
                explanation = f"Application denied. The lending model uses your Zip Code as a proxy for risk, which leads to a systemic denial of credit to minority applicants. Because the 2026 CFPB rule <strong>eliminated disparate impact liability</strong>, this practice is legal as long as the lender claims the zip code rule is neutral and there is no proof of explicit intent to discriminate."
                status_color = "#e74c3c"
            else:
                status = "APPROVED"
                explanation = f"Application approved. Under the 2026 framework, you are protected from explicit bias (disparate treatment), but the lender is free to apply facially neutral algorithms (such as zip code or career field) without analyzing discriminatory effects."
                status_color = "#27ae60"
                
        st.markdown(f"""
        <div style="background: rgba(0,0,0,0.2); border-radius: 16px; padding: 2rem; border-top: 4px solid {status_color}; text-align: center;">
            <span style="font-size: 0.85rem; color: #aaa; font-weight: 700; letter-spacing: 1px; text-transform: uppercase;">Decision Outcome</span>
            <h2 style="color: {status_color}; margin: 0.5rem 0 1rem 0; font-family: 'Playfair Display', serif; font-size: 2.5rem; font-weight: 900;">{status}</h2>
            <div style="text-align: left; background: rgba(255,255,255,0.03); border-radius: 12px; padding: 1.5rem; border: 1px solid rgba(255,255,255,0.05);">
                <p style="color: #ccc; line-height: 1.6; margin: 0; font-size: 0.95rem;">{explanation}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div class='gold-divider'></div>", unsafe_allow_html=True)

# ============================================================
# DATA EXPLORER PAGE (CONTINUED)
# ============================================================

elif page == "📊 Data Explorer":
    # Hero was already rendered in first part
    # Continue with tabs content
    
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Legislative Votes", "⚖️ Protected Classes Evolution", "📈 Timeline Metrics", "🔍 Comparison Tool"])
    
    with tab1:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">📋 Legislative Vote History</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                Overwhelming bipartisan support characterized ECOA's passage—a unity rarely seen in American politics. 
                The 1976 amendments saw slightly more dissent as the scope expanded beyond women's rights into broader civil rights territory.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        vote_data = {
            "Vote": [
                "House Passage (Feb 1974)",
                "Senate Passage (Jun 1974)", 
                "House Conference (Oct 1974)",
                "Senate Final (Oct 1974)",
                "1976 Amendments House",
                "1976 Amendments Senate"
            ],
            "Yes": [282, 89, 355, 97, 320, 85],
            "No": [94, 0, 1, 0, 45, 2],
            "Present/Not Voting": [37, 11, 76, 3, 46, 13],
            "Margin": ["75.0%", "100%", "99.7%", "100%", "87.7%", "97.7%"]
        }
        
        df_votes = pd.DataFrame(vote_data)
        
        table_html = """<table class="data-table">
    <thead>
        <tr>
            <th>Vote</th>
            <th style="text-align: center;">Yes</th>
            <th style="text-align: center;">No</th>
            <th style="text-align: center;">Present/NV</th>
            <th style="text-align: center;">Margin</th>
        </tr>
    </thead>
    <tbody>"""
        
        for _, row in df_votes.iterrows():
            margin_color = "#27ae60" if float(row["Margin"].rstrip("%")) > 90 else "#F39C12" if float(row["Margin"].rstrip("%")) > 75 else "#e74c3c"
            table_html += f"""<tr>
        <td><strong style="color: #e0e0e0;">{row["Vote"]}</strong></td>
        <td style="text-align: center; color: #27ae60; font-weight: 700;">{row["Yes"]}</td>
        <td style="text-align: center; color: #e74c3c; font-weight: 700;">{row["No"]}</td>
        <td style="text-align: center; color: #aaa;">{row["Present/Not Voting"]}</td>
        <td style="text-align: center; color: {margin_color}; font-weight: 700;">{row["Margin"]}</td>
    </tr>"""
            
        table_html += """</tbody>
</table>"""
        st.markdown(table_html, unsafe_allow_html=True)
        
        # Vote visualization
        st.markdown("""
        <div class="section-header" style="margin-top: 2rem;">
            <div class="section-number">09</div>
            <div class="section-title">Vote Margin Visualization</div>
        </div>
        """, unsafe_allow_html=True)
        
        for _, row in df_votes.iterrows():
            margin_val = float(row["Margin"].rstrip("%"))
            st.markdown(f"""
            <div class="compare-bar-container">
                <div class="compare-bar-label">
                    <span>{row["Vote"]}</span>
                    <span style="color: #D4AF37; font-weight: 700;">{row["Margin"]}</span>
                </div>
                <div class="compare-bar">
                    <div class="compare-bar-fill compare-bar-before" style="width: {margin_val}%;">
                        {row["Yes"]}–{row["No"]}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="glass-card" style="margin-top: 2rem;">
            <h4 style="color: #D4AF37; margin-top: 0;">🔍 Key Insight</h4>
            <p style="color: #e0e0e0; line-height: 1.8;">
                The Senate's unanimous 89–0 vote and the House conference report's 355–1 margin demonstrate that 
                ECOA was not controversial in 1974. The only dissent came from representatives who believed the 
                bill didn't go far enough (like Leonor Sullivan) or from procedural objections. This bipartisan 
                consensus makes the 2026 rollback historically anomalous.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with tab2:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">⚖️ Protected Classes Evolution</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                ECOA expanded from a women's rights statute to a comprehensive fair lending law through the 1976 amendments. 
                This expansion was championed by Representative Leonor Sullivan, who called the original act "weak."
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Evolution timeline
        evolution_steps = [
            {"year": "1974 Original", "classes": ["Sex", "Marital Status"], "color": "#E67E22"},
            {"year": "1976 Amendments", "classes": ["Race", "Color", "Religion", "National Origin", "Age", "Public Assistance"], "color": "#27AE60"}
        ]
        
        st.markdown("""
        <div class="step-container">
            <div class="step">
                <div class="step-circle">1</div>
                <div class="step-label">1974 Original<br><small style="color: #E67E22;">2 Classes</small></div>
            </div>
            <div class="step">
                <div class="step-circle">2</div>
                <div class="step-label">1976 Expansion<br><small style="color: #27AE60;">+6 Classes</small></div>
            </div>
            <div class="step">
                <div class="step-circle">3</div>
                <div class="step-label">2010 Dodd-Frank<br><small style="color: #3498DB;">CFPB Transfer</small></div>
            </div>
            <div class="step">
                <div class="step-circle">4</div>
                <div class="step-label">2026 Rollback<br><small style="color: #E74C3C;">Enforcement Gutted</small></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Protected classes grid
        st.markdown("""
        <div class="section-header" style="margin-top: 2rem;">
            <div class="section-number">10</div>
            <div class="section-title">All Protected Classes (1976–Present)</div>
        </div>
        """, unsafe_allow_html=True)
        
        classes_data = [
            {"class": "Race", "added": "1976", "icon": "🏿", "description": "Prohibits discrimination based on racial identity"},
            {"class": "Color", "added": "1976", "icon": "🎨", "description": "Prohibits discrimination based on skin color"},
            {"class": "Religion", "added": "1976", "icon": "⛪", "description": "Prohibits discrimination based on religious belief or practice"},
            {"class": "National Origin", "added": "1976", "icon": "🌍", "description": "Prohibits discrimination based on country of origin or ancestry"},
            {"class": "Sex", "added": "1974", "icon": "⚧", "description": "Prohibits discrimination based on gender (interpreted to include gender identity)"},
            {"class": "Marital Status", "added": "1974", "icon": "💍", "description": "Prohibits discrimination based on married, single, divorced, or widowed status"},
            {"class": "Age", "added": "1976", "icon": "🎂", "description": "Prohibits discrimination against applicants who have capacity to contract (typically 18+)"},
            {"class": "Public Assistance", "added": "1976", "icon": "🏛️", "description": "Prohibits discrimination against recipients of government benefits (welfare, Social Security, etc.)"}
        ]
        
        cols = st.columns(4)
        for i, cls in enumerate(classes_data):
            with cols[i % 4]:
                badge_color = "#D4AF37" if cls["added"] == "1974" else "#27AE60"
                st.markdown(f"""
                <div class="glass-card" style="text-align: center; min-height: 200px; display: flex; flex-direction: column; justify-content: center;">
                    <div style="font-size: 3rem; margin-bottom: 0.5rem;">{cls["icon"]}</div>
                    <h4 style="color: #fff; margin: 0.5rem 0; font-size: 1.1rem;">{cls["class"]}</h4>
                    <span class="badge" style="background: {badge_color}20; color: {badge_color}; border: 1px solid {badge_color}40; font-size: 0.7rem; margin: 0.5rem 0;">
                        Added {cls["added"]}
                    </span>
                    <p style="color: #aaa; font-size: 0.85rem; line-height: 1.5; margin-top: 0.5rem;">{cls["description"]}</p>
                </div>
                """, unsafe_allow_html=True)
        
        # Additional protections
        st.markdown("""
        <div class="glass-card" style="margin-top: 2rem;">
            <h4 style="color: #D4AF37; margin-top: 0;">🛡️ Additional Protections (1976)</h4>
            <p style="color: #e0e0e0; line-height: 1.8;">
                The 1976 amendments also added protection for the <strong>good-faith exercise of rights under the Consumer Credit Protection Act</strong>. 
                This prevents creditors from retaliating against consumers who assert their legal rights—such as disputing billing errors 
                or filing complaints with regulators.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">📈 Timeline Metrics</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                Key statistics and milestones across ECOA's 50+ year history.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        metrics = [
            {"label": "Years Since Enactment", "value": 2026 - 1974, "suffix": "years", "icon": "📅"},
            {"label": "Protected Classes", "value": 8, "suffix": "classes", "icon": "🛡️"},
            {"label": "Legislative Champions", "value": 7, "suffix": "key figures", "icon": "👥"},
            {"label": "Major Amendments", "value": 2, "suffix": "expansions", "icon": "📜"},
            {"label": "Original House Margin", "value": 75, "suffix": "%", "icon": "🏛️"},
            {"label": "Original Senate Margin", "value": 100, "suffix": "%", "icon": "🗳️"},
            {"label": "Days Until 2026 Rule", "value": max(0, (date(2026, 7, 21) - date.today()).days), "suffix": "days", "icon": "⏰"},
            {"label": "States with Stronger Laws", "value": "20+", "suffix": "states", "icon": "🏛️"}
        ]
        
        cols = st.columns(4)
        for i, metric in enumerate(metrics):
            with cols[i % 4]:
                st.markdown(f"""
                <div class="metric-card" style="min-height: 150px; display: flex; flex-direction: column; justify-content: center;">
                    <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">{metric["icon"]}</div>
                    <div class="metric-value" style="font-size: 2rem;">{metric["value"]}</div>
                    <div class="metric-label" style="font-size: 0.8rem;">{metric["suffix"]}</div>
                    <div style="color: #aaa; font-size: 0.75rem; margin-top: 0.5rem;">{metric["label"]}</div>
                </div>
                """, unsafe_allow_html=True)
        
        # Enforcement timeline
        st.markdown("""
        <div class="section-header" style="margin-top: 2rem;">
            <div class="section-number">11</div>
            <div class="section-title">Enforcement Authority Timeline</div>
        </div>
        """, unsafe_allow_html=True)
        
        enforcement_data = [
            {"period": "1974–2010", "agency": "Federal Reserve Board", "regulation": "Regulation B", "notes": "Original enforcer. Created advisory council."},
            {"period": "2010–2026", "agency": "CFPB", "regulation": "Regulation B (transferred)", "notes": "Dodd-Frank transfer. Aggressive disparate impact testing."},
            {"period": "2026–Present", "agency": "CFPB (narrowed)", "regulation": "Regulation B (amended)", "notes": "Disparate impact eliminated. State AGs become primary enforcers."}
        ]
        
        table_html2 = """<table class="data-table">
    <thead>
        <tr>
            <th>Period</th>
            <th>Enforcing Agency</th>
            <th>Regulation</th>
            <th>Key Characteristics</th>
        </tr>
    </thead>
    <tbody>"""
        
        for item in enforcement_data:
            period_color = "#27AE60" if "1974" in item["period"] else "#3498DB" if "2010" in item["period"] else "#E74C3C"
            table_html2 += f"""<tr>
        <td><span style="color: {period_color}; font-weight: 700;">{item["period"]}</span></td>
        <td>{item["agency"]}</td>
        <td>{item["regulation"]}</td>
        <td>{item["notes"]}</td>
    </tr>"""
            
        table_html2 += """</tbody>
</table>"""
        st.markdown(table_html2, unsafe_allow_html=True)
    
    with tab4:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">🔍 Before vs. After Comparison Tool</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                Interactive comparison of ECOA enforcement before and after the July 21, 2026 CFPB rule.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        comparison_items = [
            {
                "aspect": "Disparate Impact Liability",
                "before": "Prohibited. Lenders liable for neutral policies with discriminatory effects.",
                "before_score": 100,
                "after": "Eliminated. Only intentional discrimination actionable.",
                "after_score": 0,
                "critical": True
            },
            {
                "aspect": "Discouragement Prohibition",
                "before": "Broad. Covers marketing, branch locations, advertising strategies.",
                "before_score": 90,
                "after": "Narrowed. Only explicit oral/written statements of intent.",
                "after_score": 20,
                "critical": True
            },
            {
                "aspect": "Special Purpose Credit Programs",
                "before": "Robust. For-profit programs can use race/sex as criteria.",
                "before_score": 85,
                "after": "Gutted. Cannot use race/sex; impossible evidentiary burden.",
                "after_score": 10,
                "critical": True
            },
            {
                "aspect": "Algorithmic Bias Testing",
                "before": "Aggressive. CFPB actively tests AI models for disparate impact.",
                "before_score": 80,
                "after": "Weakened. No disparate impact tool to detect hidden bias.",
                "after_score": 15,
                "critical": False
            },
            {
                "aspect": "Small Business Data (Section 1071)",
                "before": "Comprehensive. Extensive data collection on women/minority-owned businesses.",
                "before_score": 75,
                "after": "Scaled back. Threshold raised; data points reduced; delayed to 2028.",
                "after_score": 25,
                "critical": False
            },
            {
                "aspect": "State Law Backstops",
                "before": "Supplemental. States provide additional protections.",
                "before_score": 60,
                "after": "Primary. States become main enforcers as federal government retreats.",
                "after_score": 70,
                "critical": False
            },
            {
                "aspect": "Fair Housing Act (Housing Credit)",
                "before": "Parallel protection. FHA recognizes disparate impact for mortgages.",
                "before_score": 90,
                "after": "Unchanged. FHA still protects housing-related credit.",
                "after_score": 90,
                "critical": False
            }
        ]
        
        for item in comparison_items:
            st.markdown(f"""
            <div style="margin: 1.5rem 0;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                    <h4 style="color: #fff; margin: 0; font-size: 1.1rem;">{item["aspect"]} {'<<span style="color: #e74c3c; font-size: 0.8rem;">[CRITICAL]</span>' if item["critical"] else ''}</h4>
                </div>
                <div style="display: flex; gap: 1rem; margin-bottom: 0.5rem;">
                    <div style="flex: 1;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 0.3rem;">
                            <span style="color: #27ae60; font-size: 0.85rem; font-weight: 700;">BEFORE (Pre-2026)</span>
                            <span style="color: #27ae60; font-size: 0.85rem;">{item["before_score"]}%</span>
                        </div>
                        <div class="compare-bar">
                            <div class="compare-bar-fill compare-bar-before" style="width: {item["before_score"]}%;"></div>
                        </div>
                        <p style="color: #aaa; font-size: 0.85rem; margin-top: 0.3rem; line-height: 1.4;">{item["before"]}</p>
                    </div>
                    <div style="flex: 1;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 0.3rem;">
                            <span style="color: #e74c3c; font-size: 0.85rem; font-weight: 700;">AFTER (July 2026)</span>
                            <span style="color: #e74c3c; font-size: 0.85rem;">{item["after_score"]}%</span>
                        </div>
                        <div class="compare-bar">
                            <div class="compare-bar-fill compare-bar-after" style="width: {item["after_score"]}%;"></div>
                        </div>
                        <p style="color: #aaa; font-size: 0.85rem; margin-top: 0.3rem; line-height: 1.4;">{item["after"]}</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # Overall score
        before_total = sum(item["before_score"] for item in comparison_items) / len(comparison_items)
        after_total = sum(item["after_score"] for item in comparison_items) / len(comparison_items)
        
        st.markdown(f"""
        <div class="warning-box" style="margin-top: 2rem;">
            <h3 style="color: #e74c3c; margin-top: 0; text-align: center;">Overall Protection Score</h3>
            <div style="display: flex; justify-content: center; gap: 3rem; margin: 2rem 0;">
                <div style="text-align: center;">
                    <div style="font-size: 3rem; font-weight: 900; color: #27ae60; font-family: 'Playfair Display', serif;">{before_total:.0f}%</div>
                    <div style="color: #aaa; font-size: 0.9rem;">Before July 2026</div>
                </div>
                <div style="display: flex; align-items: center; font-size: 2rem; color: #D4AF37;">→</div>
                <div style="text-align: center;">
                    <div style="font-size: 3rem; font-weight: 900; color: #e74c3c; font-family: 'Playfair Display', serif;">{after_total:.0f}%</div>
                    <div style="color: #aaa; font-size: 0.9rem;">After July 2026</div>
                </div>
            </div>
            <p style="text-align: center; color: #e0e0e0; font-size: 1.1rem;">
                Federal ECOA enforcement protection drops by <strong style="color: #e74c3c;">{before_total - after_total:.0f} percentage points</strong>.
                State laws and the Fair Housing Act partially compensate, but significant gaps remain.
            </p>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# LEARNING CENTER PAGE
# ============================================================

elif page == "🎓 Learning Center":
    st.markdown("""
    <div class="hero-container" style="padding: 2rem;">
        <h1 style="text-align: center; margin-bottom: 1rem;">Learning Center</h1>
        <p style="text-align: center; color: #aaa; max-width: 700px; margin: 0 auto;">
            Interactive quizzes, case studies, glossary, and resources to master ECOA's history, impact, and current crisis.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs(["📝 Interactive Quiz", "📚 Case Studies", "📖 Glossary", "🔗 Resources"])
    
    with tab1:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">📝 Test Your ECOA Knowledge</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                8 questions covering history, legislative process, protected classes, and the 2026 crisis. 
                Score 6+ to earn the ECOA Champion badge!
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Initialize quiz state
        if 'quiz_score' not in st.session_state:
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = [False] * len(QUIZ_QUESTIONS)
            st.session_state.quiz_selected = [None] * len(QUIZ_QUESTIONS)
            st.session_state.quiz_submitted = False
        
        if not st.session_state.quiz_submitted:
            for i, q in enumerate(QUIZ_QUESTIONS):
                st.markdown(f"""
                <div class="glass-card" style="margin: 1.5rem 0;">
                    <h4 style="color: #D4AF37; margin-top: 0;">Question {i+1}</h4>
                    <p style="color: #e0e0e0; font-size: 1.05rem; line-height: 1.6; margin-bottom: 1rem;">{q["question"]}</p>
                </div>
                """, unsafe_allow_html=True)
                
                selected = st.radio(
                    f"Select your answer for Question {i+1}:",
                    q["options"],
                    key=f"q_{i}",
                    index=None,
                    label_visibility="collapsed"
                )
                
                if selected:
                    st.session_state.quiz_selected[i] = q["options"].index(selected)
            
            if st.button("🚀 Submit Quiz", type="primary", use_container_width=True):
                st.session_state.quiz_submitted = True
                st.session_state.quiz_score = sum(
                    1 for i, q in enumerate(QUIZ_QUESTIONS) 
                    if st.session_state.quiz_selected[i] == q["correct"]
                )
                st.rerun()
        
        else:
            # Show results
            score = st.session_state.quiz_score
            total = len(QUIZ_QUESTIONS)
            percentage = (score / total) * 100
            
            if percentage >= 75:
                badge_color = "#27ae60"
                badge_text = "🏆 ECOA CHAMPION"
                message = "Outstanding! You have mastered ECOA's history, champions, and current crisis."
            elif percentage >= 50:
                badge_color = "#F39C12"
                badge_text = "⭐ ECOA SCHOLAR"
                message = "Good work! You understand the basics, but there's more to explore."
            else:
                badge_color = "#e74c3c"
                badge_text = "📚 ECOA STUDENT"
                message = "Keep learning! Review the history and current crisis sections."
            
            st.markdown(f"""
            <div style="text-align: center; padding: 3rem; background: linear-gradient(135deg, rgba(212, 175, 55, 0.1), rgba(22, 33, 62, 0.5)); border-radius: 20px; border: 2px solid {badge_color}; margin: 2rem 0;">
                <div style="font-size: 4rem; margin-bottom: 1rem;">{badge_text.split()[0]}</div>
                <div style="font-size: 1.5rem; font-weight: 900; color: {badge_color}; font-family: 'Playfair Display', serif; margin-bottom: 1rem;">
                    {badge_text.split()[1]}
                </div>
                <div style="font-size: 3rem; font-weight: 900; color: #fff; font-family: 'Playfair Display', serif; margin: 1rem 0;">
                    {score}/{total}
                </div>
                <div style="color: #aaa; font-size: 1.1rem; margin-bottom: 1rem;">{percentage:.0f}% Correct</div>
                <p style="color: #e0e0e0; font-size: 1rem;">{message}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Show detailed results
            for i, q in enumerate(QUIZ_QUESTIONS):
                user_answer = st.session_state.quiz_selected[i]
                correct = user_answer == q["correct"]
                
                status_icon = "✅" if correct else "❌"
                status_color = "#27ae60" if correct else "#e74c3c"
                
                with st.expander(f"{status_icon} Question {i+1}: {q['question'][:60]}...", expanded=not correct):
                    st.markdown(f"""
                    <div style="padding: 1rem 0;">
                        <p style="color: #e0e0e0; margin-bottom: 1rem;"><strong>Your Answer:</strong> <span style="color: {status_color};">{q["options"][user_answer] if user_answer is not None else "Not answered"}</span></p>
                        <p style="color: #e0e0e0; margin-bottom: 1rem;"><strong>Correct Answer:</strong> <span style="color: #27ae60;">{q["options"][q["correct"]]}</span></p>
                        <div style="background: rgba(0,0,0,0.2); border-radius: 12px; padding: 1.5rem; border-left: 4px solid #D4AF37;">
                            <p style="color: #D4AF37; font-weight: 700; margin: 0 0 0.5rem 0;">Explanation</p>
                            <p style="color: #ccc; margin: 0; line-height: 1.6;">{q["explanation"]}</p>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            
            if st.button("🔄 Retake Quiz", use_container_width=True):
                st.session_state.quiz_submitted = False
                st.session_state.quiz_score = 0
                st.session_state.quiz_selected = [None] * len(QUIZ_QUESTIONS)
                st.rerun()
    
    with tab2:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">📚 Case Studies</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                Real stories that illuminate ECOA's human impact—from personal humiliation to structural change, and the threats ahead.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        for i, case in enumerate(CASE_STUDIES):
            with st.expander(f"📖 Case Study {i+1}: {case['title']}", expanded=(i==0)):
                st.markdown(f"""<div class="case-study">
<div style="display: flex; gap: 1rem; margin-bottom: 1.5rem; flex-wrap: wrap;">
<span class="badge badge-gold">Year: {case["year"]}</span>
<span class="badge" style="background: rgba(155, 89, 182, 0.15); color: #9b59b6; border: 1px solid rgba(155, 89, 182, 0.3);">Protagonist: {case["protagonist"]}</span>
</div>

<h4 style="color: #fff; margin-top: 0;">The Scenario</h4>
<p style="color: #e0e0e0; line-height: 1.8; margin-bottom: 1.5rem;">{case["scenario"]}</p>

<h4 style="color: #D4AF37;">The Outcome</h4>
<p style="color: #e0e0e0; line-height: 1.8; margin-bottom: 1.5rem;">{case["outcome"]}</p>

<div style="background: rgba(0,0,0,0.2); border-radius: 12px; padding: 1.5rem; border-left: 4px solid #27ae60;">
<h5 style="color: #27ae60; margin-top: 0; margin-bottom: 0.5rem;">💡 Key Lesson</h5>
<p style="color: #ccc; margin: 0; line-height: 1.6;">{case["lesson"]}</p>
</div>
</div>""", unsafe_allow_html=True)
    
    with tab3:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">📖 ECOA Glossary</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                Essential terms for understanding ECOA, fair lending, and the current regulatory landscape.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Searchable glossary
        search_term = st.text_input("🔍 Search glossary terms...", placeholder="Type to filter terms...")
        
        filtered_glossary = {k: v for k, v in GLOSSARY.items() if search_term.lower() in k.lower() or search_term.lower() in v.lower()} if search_term else GLOSSARY
        
        if not filtered_glossary:
            st.markdown("""
            <div style="text-align: center; padding: 3rem; color: #aaa;">
                <p>No terms match your search. Try a different keyword.</p>
            </div>
            """, unsafe_allow_html=True)
        
        for term, definition in filtered_glossary.items():
            with st.expander(f"📖 {term}", expanded=(len(filtered_glossary) <= 5)):
                st.markdown(f"""
                <div style="padding: 1rem 0;">
                    <p style="color: #e0e0e0; line-height: 1.8; font-size: 1.05rem;">{definition}</p>
                </div>
                """, unsafe_allow_html=True)
        
        # Tag cloud of all terms
        st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="section-header">
            <div class="section-number">12</div>
            <div class="section-title">Term Cloud</div>
        </div>
        """, unsafe_allow_html=True)
        
        tags_html = "".join([f'<span class="tag">{term}</span>' for term in GLOSSARY.keys()])
        st.markdown(f"""
        <div class="tag-cloud">
            {tags_html}
        </div>
        """, unsafe_allow_html=True)
    
    with tab4:
        st.markdown("""
        <div class="info-box">
            <h4 style="color: #3498db; margin-top: 0;">🔗 Official Resources & References</h4>
            <p style="color: #e0e0e0; line-height: 1.6;">
                Primary sources, regulatory guidance, and advocacy resources for deeper research.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        for resource in RESOURCES:
            st.markdown(f"""
            <a href="{resource["url"]}" target="_blank" class="resource-link">
                <div class="resource-icon">{resource["icon"]}</div>
                <div class="resource-content">
                    <h4>{resource["title"]}</h4>
                    <p>{resource["description"]}</p>
                </div>
                <div style="color: #D4AF37; font-size: 1.5rem;">→</div>
            </a>
            """, unsafe_allow_html=True)
        
        # Additional reading
        st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="section-header">
            <div class="section-number">13</div>
            <div class="section-title">Recommended Reading</div>
        </div>
        """, unsafe_allow_html=True)
        
        readings = [
            {"title": "The 50-Year Battle for Women's Credit", "author": "Greta Krippner, University of Michigan", "type": "Academic Analysis"},
            {"title": "Margaret Heckler: Architect of ECOA", "author": "Congressional Biography", "type": "Legislative History"},
            {"title": "Lindy Boggs: The Decisive Gambit", "author": "Oral History Project", "type": "Primary Source"},
            {"title": "Algorithmic Discrimination in Lending", "author": "CFPB Research", "type": "Regulatory Research"},
            {"title": "State Fair Lending Laws Post-2026", "author": "National Consumer Law Center", "type": "Legal Analysis"}
        ]
        
        for reading in readings:
            st.markdown(f"""
            <div class="glass-card" style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h4 style="color: #fff; margin: 0 0 0.3rem 0; font-size: 1.1rem;">{reading["title"]}</h4>
                    <p style="color: #aaa; margin: 0; font-size: 0.9rem;">{reading["author"]}</p>
                </div>
                <span class="badge badge-gold" style="font-size: 0.75rem;">{reading["type"]}</span>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# FOOTER (ALL PAGES)
# ============================================================

st.markdown("""
<div class="gold-divider"></div>
<div style="text-align: center; padding: 3rem 2rem; background: linear-gradient(135deg, rgba(22, 33, 62, 0.5), rgba(15, 12, 41, 0.7)); border-radius: 20px; margin: 2rem 0; border: 1px solid rgba(212, 175, 55, 0.2);">
    <div style="font-size: 3rem; margin-bottom: 1rem;">⚖️</div>
    <h2 style="color: #D4AF37; font-family: 'Playfair Display', serif; margin-bottom: 1rem;">The Fight Continues</h2>
    <p style="color: #e0e0e0; max-width: 600px; margin: 0 auto 2rem auto; line-height: 1.8; font-size: 1.1rem;">
        From coverture to algorithms, the battle for fair lending is never truly won. 
        It must be fought anew in every generation—in courts, in Congress, in statehouses, and in the code that now decides who gets credit.
    </p>
    <div style="display: flex; justify-content: center; gap: 2rem; flex-wrap: wrap; margin-bottom: 2rem;">
        <div style="text-align: center;">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">📅</div>
            <div style="color: #D4AF37; font-weight: 700;">1974</div>
            <div style="color: #aaa; font-size: 0.85rem;">Enacted</div>
        </div>
        <div style="color: #D4AF37; font-size: 2rem; display: flex; align-items: center;">→</div>
        <div style="text-align: center;">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">🛡️</div>
            <div style="color: #D4AF37; font-weight: 700;">1976</div>
            <div style="color: #aaa; font-size: 0.85rem;">Expanded</div>
        </div>
        <div style="color: #D4AF37; font-size: 2rem; display: flex; align-items: center;">→</div>
        <div style="text-align: center;">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">⚠️</div>
            <div style="color: #e74c3c; font-weight: 700;">2026</div>
            <div style="color: #aaa; font-size: 0.85rem;">Threatened</div>
        </div>
        <div style="color: #D4AF37; font-size: 2rem; display: flex; align-items: center;">→</div>
        <div style="text-align: center;">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">❓</div>
            <div style="color: #D4AF37; font-weight: 700;">Future</div>
            <div style="color: #aaa; font-size: 0.85rem;">Uncertain</div>
        </div>
    </div>
    <p style="color: #666; font-size: 0.85rem; margin: 0;">
        Built for educational purposes • Data current as of May 2026 • Not legal advice
    </p>
</div>
""", unsafe_allow_html=True)