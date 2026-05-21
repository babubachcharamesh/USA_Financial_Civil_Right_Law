# Equal Credit Opportunity Act (ECOA) - Interactive History & Explorer

⚖️ **A 50-Year Fair Lending Legislative Journey, Interactive Simulator, and Regulatory Analysis Portal**

Welcome to the **Equal Credit Opportunity Act (ECOA) Interactive History & Explorer**. This is a premium, highly interactive Streamlit application designed to explore the 50-year evolution of fair lending protections in the United States, tracking the path from the eradication of historical doctrines like *coverture* in 1974 to the modern regulatory shifts of the mid-2020s.

---

## 🌟 Application Features

The portal is organized into three primary sections, accessible via the sidebar navigation:

### 1. 🏛️ Overview & Interactive Simulator
* **Interactive Credit Rights Simulator:** Experience how credit applications are processed under different legal regimes. Set up custom applicant profiles (gender, marital status, age, income, credit score, and ZIP code as a racial proxy) and compare outcomes across three distinct eras:
  * **Pre-1974 (Coverture Era):** Lenders systematically deny credit to single or married women without male co-signers.
  * **1974–2026 (Active ECOA / Disparate Impact Era):** Strong federal protections block explicit bias and facially neutral lending policies that have a disproportionate negative impact on protected classes.
  * **Post-2026 (Modern Rollback Era):** Visualizes the regulatory shift following the elimination of disparate impact liability, demonstrating how algorithmic proxies (like ZIP code) can lead to systemic denials.
* **Historical Timeline:** Explore the core milestones of the ECOA, from its bipartisan passage in 1974 and the 1976 expansion to the Dodd-Frank transfer of authority (2010) and the Chevron deference repeal (Loper Bright, 2024).

### 2. 📊 Data Explorer
* **Legislative Vote Analysis:** Review historical vote records for the original 1974 Act and the 1976 amendments in both the House and Senate. Visualizes margins showing the overwhelming bipartisan consensus of the era.
* **Protected Classes Evolution:** Trace how the original two protected categories (Sex and Marital Status) expanded in 1976 to encompass eight categories (Race, Color, Religion, National Origin, Age, and Public Assistance).
* **Enforcement Authority Timeline:** A detailed breakdown of the regulatory transition of power from the Federal Reserve Board to the CFPB.
* **Before vs. After Comparison Tool:** A side-by-side comparative metric board analyzing changes in Disparate Impact, discouragement definitions, Special Purpose Credit Programs (SPCPs), algorithmic bias testing, and Section 1071 small business data reporting, computing an overall protection index score.

### 3. 🎓 Learning Center
* **Interactive Quiz:** Test your knowledge with a comprehensive 8-question multiple-choice quiz covering key figures (such as Lindy Boggs and Margaret Heckler), case law, and modern enforcement. Correct/incorrect answers are detailed with extensive context. Earn badges: `ECOA Champion`, `ECOA Scholar`, or `ECOA Student`.
* **Deep-Dive Case Studies:** Read the real stories behind the legislation, including:
  * *The Widow's Dilemma:* Lindy Boggs's personal motivation.
  * *The Attorney Denied:* Margaret Heckler's mortgage rejection.
  * *The Algorithmic Blindspot:* AI models in the post-2026 era.
  * *The SPCP Shutdown:* The restriction of targeted programs like the Denver Women's Bank.
* **Searchable Glossary & Term Cloud:** A comprehensive guide to fair lending terminology, from *femme covert* to *Chevron deference* and *disparate impact*.
* **Primary Resource Library:** Direct links to official PDFs of Public Law 93-495, Cornell Law's US Code, eCFR Regulation B, and academic readings.

---

## 🛠️ Technology Stack & Styling

* **Core Language:** Python 3.12+
* **Framework:** Streamlit (v1.57.0+)
* **Data Processing:** Pandas (v3.0.3+)
* **Aesthetics & UI:** Modern dark mode with custom CSS styling featuring:
  * Glassmorphism cards with subtle borders and blur effects.
  * Premium color palette using HSL gold tones (`#D4AF37`), deep charcoal backgrounds, and smooth gradients.
  * Micro-animations and scale effects on hover for buttons, badges, and card components.
  * Custom typographic hierarchies importing Google Fonts (`Playfair Display` and `Inter`).

---

## 🚀 Running the App Locally

To set up and run the application on your local machine, follow these steps:

### Prerequisites
Make sure you have Python 3.10+ (Python 3.12 recommended) installed on your system.

### Step 1: Clone or Copy the Project
Ensure you are in the project folder containing the files:
```bash
cd USA_Financial_Civil_Rights_Laws
```

### Step 2: Install Dependencies
You can install the required packages using `pip` or the fast `uv` package manager.

**Using standard pip:**
```bash
pip install -r requirements.txt
```

**Using uv (recommended):**
```bash
uv pip install -r requirements.txt
# OR run directly using uv run
uv run streamlit run main.py
```

### Step 3: Run the Streamlit App
Launch the local web server:
```bash
streamlit run main.py
```
The application will automatically open in your default browser at `http://localhost:8501`.

---

## ☁️ Deploying to Streamlit Community Cloud (streamlit.app)

Deploying this application to Streamlit Community Cloud is simple and completely free. Follow these instructions:

### Step 1: Push Code to GitHub
1. Create a public repository on GitHub (e.g., `usa-financial-civil-rights-laws`).
2. Initialize git in your local project directory (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit of ECOA Explorer app"
   ```
3. Link your local repository to GitHub and push:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/usa-financial-civil-rights-laws.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Create a Streamlit Cloud Account
1. Go to [Streamlit Share / Streamlit Community Cloud](https://share.streamlit.io/).
2. Click **Sign in** and authorize with your GitHub account.

### Step 3: Configure and Deploy the App
1. Once logged into the Streamlit dashboard, click the **New app** button.
2. Select your repository: `YOUR_USERNAME/usa-financial-civil-rights-laws`.
3. Set the branch to `main`.
4. Set the **Main file path** to `main.py`.
5. Under the *Advanced settings* (optional), you can select the Python version (Python 3.11 or 3.12 is recommended).
6. Click **Deploy!**

Your application will build, install the dependencies listed in `requirements.txt`, and go live at a custom URL (e.g., `https://usa-financial-civil-rights-laws.streamlit.app/`).

---

## 📂 Repository File Structure
```
├── .gitignore             # Git ignore configurations (virtual environments, cache files)
├── README.md              # Detailed project information and guide (this file)
├── main.py                # Main Streamlit application containing layouts, CSS, and logic
├── pyproject.toml         # Python project configuration and uv packaging metadata
├── requirements.txt       # Streamlit deployment dependencies
└── uv.lock                # Locked dependency tree (optional for standard pip)
```

---

## ⚖️ Legal Disclaimer
This application is created for educational, research, and informational purposes. It does not constitute legal, financial, or regulatory compliance advice. For actual compliance questions or fair lending complaints, refer to official CFPB, Federal Reserve, or legal counsel.
