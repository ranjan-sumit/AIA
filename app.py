# import streamlit as st
# import pandas as pd
# import numpy as np
# import plotly.express as px
# import plotly.graph_objects as go
# from plotly.subplots import make_subplots
# from streamlit_extras.metric_cards import style_metric_cards

# # Domain configuration with all questions
# DOMAINS = {
#     "AI Readiness": {
#         "weight": 0.15,
#         "color": "#4e79a7",
#         "questions": [
#             ("Data Integration Maturity", "How many data sources are integrated?"),
#             ("Data Quality Index", "% of data assets with quality metrics"),
#             ("Cloud Infrastructure Score", "% of AI workloads on cloud"),
#             ("AI Talent Ratio", "FTEs with AI certs per 100 employees"),
#             ("Policy Coverage", "% of AI domains covered by policies"),
#             ("Budget Allocation", "AI budget as % of IT budget"),
#             ("Leadership Engagement", "C-suite AI reviews per quarter"),
#             ("Stakeholder Alignment", "Depts with AI KPIs in reviews")
#         ],
#         "options": [
#             ["<3 sources", "3-5 sources", "6-10 sources", "11-20 sources", ">20 sources"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
#             ["0", "0.1-0.5", "0.6-1.0", "1.1-2.0", ">2.0"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-1%", "1.1-3%", "3.1-5%", "5.1-8%", ">8%"],
#             ["0", "1", "2", "3", "4+"],
#             ["0", "1", "2", "3", "4+"]
#         ]
#     },
#     "AI Use Cases & Risks": {
#         "weight": 0.20,
#         "color": "#f28e2c",
#         "questions": [
#             ("Use Case ROI Tracking", "% projects with ROI metrics"),
#             ("Bias Testing Frequency", "Model validations per year"),
#             ("Explainability Coverage", "% models with explainability reports"),
#             ("Privacy Impact Assessments", "% projects with completed PIAs"),
#             ("Risk Quantification", "Models with risk scores"),
#             ("Failure Scenario Planning", "Documented failure modes per system"),
#             ("Ethical Review Cadence", "Days between ethics reviews"),
#             ("User Impact Analysis", "% use cases with impact assessments")
#         ],
#         "options": [
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0", "1", "2", "3-4", "5+"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0", "1-3", "4-5", "6-7", "8+"],
#             ["Never", ">180 days", "90-180 days", "30-89 days", "<30 days"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"]
#         ]
#     },
#     "AI Development & MLOps": {
#         "weight": 0.25,
#         "color": "#e15759",
#         "questions": [
#             ("MLOps Automation", "CI/CD pipeline coverage"),
#             ("LLM Development", "Production LLM applications"),
#             ("GenAI Integration", "Business functions using GenAI"),
#             ("Model Refresh Rate", "Days between model retraining"),
#             ("API Security", "% APIs with auth + rate limiting"),
#             ("Monitoring Coverage", "% models with monitoring"),
#             ("Feature Store Utilization", "% models using centralized features"),
#             ("Experiment Tracking", "% projects using experiment trackers"),
#             ("Containerization", "% AI workloads in containers"),
#             ("Technical Debt Ratio", "% code covered by automated tests")
#         ],
#         "options": [
#             ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
#             ["0", "1", "2-3", "4-5", "6+"],
#             ["0", "1", "2", "3", "4+"],
#             [">365", "180-365", "90-179", "30-89", "<30"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"]
#         ]
#     },
#     "AI Governance": {
#         "weight": 0.15,
#         "color": "#76b7b2",
#         "questions": [
#             ("Framework Adoption", "ISO 42001/NIST implementation"),
#             ("Model Documentation", "% models with complete model cards"),
#             ("Approval Automation", "% deployments with automated checks"),
#             ("Audit Trail Completeness", "Days of logs retained"),
#             ("Policy Enforcement", "% systems with automated controls"),
#             ("Stakeholder Transparency", "Documentation accessibility"),
#             ("Change Management", "% changes with impact assessments"),
#             ("Governance Coverage", "Lifecycle stages under governance")
#         ],
#         "options": [
#             ["None", "Planning", "Partial", "Major components", "Fully implemented"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
#             ["0", "1-30", "31-90", "91-365", ">365"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["No access", "Limited internal", "Full internal", "Limited external", "Full external"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-1 stage", "2 stages", "3 stages", "4 stages", "All 5+ stages"]
#         ]
#     },
#     "AI Security": {
#         "weight": 0.15,
#         "color": "#59a14f",
#         "questions": [
#             ("Vulnerability Frequency", "Critical flaws per 10 models"),
#             ("Red Team Cadence", "Days between penetration tests"),
#             ("Adversarial Robustness", "% models tested against attacks"),
#             ("API Protection", "% endpoints with WAF/IPS"),
#             ("Data Poisoning Defenses", "Models with data lineage"),
#             ("LLM Security", "GenAI systems with injection controls"),
#             ("SBOM Coverage", "% components with SBOM"),
#             ("Mean Time to Remediate", "Days to fix vulnerabilities")
#         ],
#         "options": [
#             [">5", "4-5", "3", "2", "0-1"],
#             ["Never", ">365", "180-365", "90-179", "<90"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             [">90", "60-90", "30-59", "15-29", "<14"]
#         ]
#     },
#     "AI Compliance": {
#         "weight": 0.10,
#         "color": "#edc949",
#         "questions": [
#             ("Regulatory Coverage", "AI regulations mapped"),
#             ("Audit Readiness", "Days to produce evidence"),
#             ("DPIA Completion", "% high-risk systems with DPIAs"),
#             ("Cross-border Compliance", "Data sovereignty implemented"),
#             ("Consent Management", "% systems with consent tracking"),
#             ("Training Effectiveness", "% training completion rate"),
#             ("Certification Status", "Months since last audit"),
#             ("Compliance Automation", "% controls monitored automatically")
#         ],
#         "options": [
#             ["0", "1", "2", "3", "4+"],
#             [">30", "21-30", "11-20", "5-10", "<4"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
#             ["0-60%", "61-70%", "71-80%", "81-90%", "91-100%"],
#             ["Never", ">24 months", "13-24 months", "7-12 months", "<6 months"],
#             ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"]
#         ]
#     }
# }

# # Initialize session state
# if 'responses' not in st.session_state:
#     st.session_state.responses = {}
# if 'domain_scores' not in st.session_state:
#     st.session_state.domain_scores = {}
# if 'overall_score' not in st.session_state:
#     st.session_state.overall_score = 0
# if 'report_generated' not in st.session_state:
#     st.session_state.report_generated = False

# # Apply custom styling
# def apply_custom_styles():
#     st.markdown("""
#     <style>
#     /* Main container */
#     .main {
#         max-width: 1000px;
#         padding: 2rem 1.5rem;
#     }
    
#     /* Headers */
#     h1 {
#         color: #2c3e50;
#         border-bottom: 3px solid #4e79a7;
#         padding-bottom: 10px;
#         margin-top: 0;
#     }
    
#     h2 {
#         color: #2c3e50;
#         border-bottom: 2px solid #76b7b2;
#         padding-bottom: 8px;
#         margin-top: 1.5rem;
#     }
    
#     /* Cards */
#     .card {
#         background-color: white;
#         border-radius: 12px;
#         box-shadow: 0 4px 12px rgba(0,0,0,0.08);
#         padding: 1.5rem;
#         margin-bottom: 1.5rem;
#         transition: transform 0.3s, box-shadow 0.3s;
#     }
    
#     .card:hover {
#         transform: translateY(-3px);
#         box-shadow: 0 6px 16px rgba(0,0,0,0.12);
#     }
    
#     /* Buttons */
#     .stButton>button {
#         border-radius: 8px;
#         font-weight: 600;
#         padding: 0.7rem 1.5rem;
#         transition: all 0.3s;
#         border: none !important;
#     }
    
#     .stButton>button:focus {
#         box-shadow: 0 0 0 0.2rem rgba(78, 121, 167, 0.25);
#     }
    
#     .stButton>button:hover {
#         transform: translateY(-2px);
#         box-shadow: 0 4px 8px rgba(0,0,0,0.1);
#     }
    
#     /* Progress bar */
#     .stProgress > div > div > div {
#         background-color: #4e79a7;
#     }
    
#     /* Questions */
#     .question-container {
#         background-color: #f8f9fa;
#         border-radius: 10px;
#         padding: 1.25rem;
#         margin-bottom: 1rem;
#         border-left: 4px solid #4e79a7;
#     }
    
#     .question-title {
#         font-size: 1.1rem;
#         font-weight: 600;
#         margin-bottom: 0.25rem;
#         color: #2c3e50;
#     }
    
#     .question-description {
#         font-size: 0.9rem;
#         color: #7f8c8d;
#         margin-bottom: 1rem;
#     }
    
#     .option-btn {
#         width: 100%;
#         margin: 0.25rem 0;
#         text-align: left;
#         padding: 0.75rem;
#         border-radius: 8px;
#         background-color: white;
#         border: 1px solid #e0e0e0;
#         transition: all 0.2s;
#     }
    
#     .option-btn:hover {
#         background-color: #e9f7fe;
#         border-color: #4e79a7;
#     }
    
#     .option-btn.selected {
#         background-color: #e9f7fe;
#         border: 2px solid #4e79a7;
#         font-weight: 600;
#     }
    
#     /* Domain headers */
#     .domain-header {
#         display: flex;
#         align-items: center;
#         padding: 0.75rem 1rem;
#         border-radius: 8px;
#         margin-bottom: 1rem;
#         color: white;
#     }
    
#     .domain-icon {
#         font-size: 1.5rem;
#         margin-right: 0.75rem;
#     }
    
#     /* Tabs */
#     .stTabs [data-baseweb="tab-list"] {
#         gap: 10px;
#     }
    
#     .stTabs [data-baseweb="tab"] {
#         height: 50px;
#         padding: 0 20px;
#         border-radius: 8px !important;
#         background-color: #e0e0e0 !important;
#         transition: all 0.3s !important;
#     }
    
#     .stTabs [aria-selected="true"] {
#         background-color: #4e79a7 !important;
#         color: white !important;
#     }
    
#     /* Metric cards */
#     .metric-container {
#         background: white;
#         border-radius: 12px;
#         padding: 1.5rem;
#         box-shadow: 0 4px 12px rgba(0,0,0,0.08);
#     }
    
#     .metric-value {
#         font-size: 2.5rem;
#         font-weight: 700;
#         color: #2c3e50;
#         text-align: center;
#         margin: 0.5rem 0;
#     }
    
#     .metric-label {
#         font-size: 1rem;
#         color: #7f8c8d;
#         text-align: center;
#         margin-bottom: 0.5rem;
#     }
    
#     /* Recommendation cards */
#     .recommendation-card {
#         background-color: #f8f9fa;
#         border-left: 4px solid #4e79a7;
#         border-radius: 8px;
#         padding: 1.25rem;
#         margin-bottom: 1rem;
#         transition: transform 0.3s;
#     }
    
#     .recommendation-card:hover {
#         transform: translateX(5px);
#     }
    
#     .recommendation-title {
#         display: flex;
#         align-items: center;
#         margin-bottom: 0.75rem;
#     }
    
#     .recommendation-icon {
#         font-size: 1.25rem;
#         margin-right: 0.5rem;
#         color: #4e79a7;
#     }
    
#     /* Responsive adjustments */
#     @media (max-width: 768px) {
#         .main {
#             padding: 1rem;
#         }
        
#         .stTabs [data-baseweb="tab"] {
#             padding: 0 10px;
#             font-size: 0.9rem;
#         }
#     }
#     </style>
#     """, unsafe_allow_html=True)

# # Helper functions
# def get_all_questions():
#     questions = []
#     for domain, data in DOMAINS.items():
#         for i, (q, desc) in enumerate(data["questions"]):
#             questions.append((domain, q, desc, i))
#     return questions

# def calculate_domain_scores():
#     domain_scores = {}
#     for domain, data in DOMAINS.items():
#         responses = []
#         for i, (q, desc) in enumerate(data["questions"]):
#             key = f"{domain}_{q}_{i}"
#             if key in st.session_state.responses:
#                 responses.append(st.session_state.responses[key])
        
#         if responses:
#             raw_score = sum(responses) / len(responses)
#             weighted_score = raw_score * data["weight"]
#             domain_scores[domain] = {
#                 "raw": raw_score,
#                 "weighted": weighted_score,
#                 "max": 5 * data["weight"],
#                 "color": data["color"],
#                 "completed": len(responses),
#                 "total": len(data["questions"])
#             }
#     return domain_scores

# def calculate_overall_score(domain_scores):
#     weighted_sum = sum([d["weighted"] for d in domain_scores.values()])
#     weights_sum = sum([DOMAINS[domain]["weight"] for domain in domain_scores])
#     return weighted_sum / weights_sum if weights_sum > 0 else 0

# def get_maturity_level(score):
#     levels = [
#         {"min": 0, "max": 1.4, "label": "Ad-hoc", "color": "#e15759", "icon": "⚠️"},
#         {"min": 1.5, "max": 2.4, "label": "Emerging", "color": "#f28e2c", "icon": "🌱"},
#         {"min": 2.5, "max": 3.4, "label": "Developing", "color": "#edc949", "icon": "🚧"},
#         {"min": 3.5, "max": 4.4, "label": "Advanced", "color": "#59a14f", "icon": "🚀"},
#         {"min": 4.5, "max": 5.0, "label": "Transformative", "color": "#4e79a7", "icon": "🏆"}
#     ]
    
#     for level in levels:
#         if level["min"] <= score <= level["max"]:
#             return level
#     return levels[0]

# def get_domain_recommendations(domain, score):
#     recommendations = {
#         "AI Readiness": [
#             "Establish data governance framework",
#             "Develop cloud migration strategy",
#             "Launch AI talent development program"
#         ],
#         "AI Use Cases & Risks": [
#             "Implement bias testing framework",
#             "Develop ROI tracking methodology",
#             "Create ethical review process"
#         ],
#         "AI Development & MLOps": [
#             "Build MLOps pipeline",
#             "Implement model monitoring system",
#             "Create feature store infrastructure"
#         ],
#         "AI Governance": [
#             "Adopt AI governance framework (e.g., ISO 42001)",
#             "Automate compliance checks",
#             "Implement model documentation standards"
#         ],
#         "AI Security": [
#             "Conduct security vulnerability assessment",
#             "Implement adversarial testing",
#             "Create incident response plan"
#         ],
#         "AI Compliance": [
#             "Map regulatory requirements",
#             "Implement consent management system",
#             "Develop audit trail system"
#         ]
#     }
    
#     priority = "Critical" if score < 2 else "High" if score < 3 else "Medium" if score < 4 else "Low"
    
#     return {
#         "priority": priority,
#         "recommendations": recommendations.get(domain, [])
#     }

# # Assessment Page
# def show_assessment():
#     apply_custom_styles()
    
#     # Header
#     st.markdown("""
#     <div class="card">
#         <div style="text-align: center;">
#             <h1 style="border-bottom: none; padding-bottom: 0; color: #2c3e50;">🚀 AI Readiness Assessment</h1>
#             <p style="font-size: 1.1rem; color: #4e79a7; margin-top: 0;">Measure your organization's AI maturity across critical domains</p>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Progress bar
#     total_questions = sum(len(data["questions"]) for data in DOMAINS.values())
#     answered = len(st.session_state.responses)
#     progress = answered / total_questions if total_questions > 0 else 0
    
#     st.markdown(f"""
#     <div style="margin-bottom: 1.5rem;">
#         <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
#             <span>Assessment Progress</span>
#             <span><strong>{answered}/{total_questions}</strong> ({progress*100:.0f}%)</span>
#         </div>
#         <div style="height: 10px; background-color: #e0e0e0; border-radius: 5px; overflow: hidden;">
#             <div style="height: 100%; width: {progress*100}%; background-color: #4e79a7; border-radius: 5px;"></div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Domain tabs
#     tabs = st.tabs(list(DOMAINS.keys()))
    
#     for idx, (domain, data) in enumerate(DOMAINS.items()):
#         with tabs[idx]:
#             st.markdown(f"""
#             <div class="domain-header" style="background-color: {data['color']}">
#                 <div class="domain-icon">{"🔹" if idx == 0 else "🔸" if idx == 1 else "🔶" if idx == 2 else "🔷" if idx == 3 else "🔷" if idx == 4 else "🔶"}</div>
#                 <h2 style="color: white; margin: 0;">{domain}</h2>
#                 <div style="margin-left: auto; background-color: rgba(255,255,255,0.2); padding: 0.25rem 0.75rem; border-radius: 20px;">
#                     Weight: {data['weight']*100}%
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)
            
#             st.markdown(f"<p style='margin-bottom: 1.5rem;'>{get_domain_description(domain)}</p>", unsafe_allow_html=True)
            
#             # Questions
#             for i, ((question, description), options) in enumerate(zip(data["questions"], data["options"])):
#                 key = f"{domain}_{question}_{i}"
#                 current_response = st.session_state.responses.get(key, 0)
                
#                 with st.container():
#                     st.markdown(f"""
#                     <div class="question-container">
#                         <div class="question-title">Q{i+1}: {question}</div>
#                         <div class="question-description">{description}</div>
#                     </div>
#                     """, unsafe_allow_html=True)
                    
#                     # Create columns for options
#                     cols = st.columns(5)
#                     for j, option in enumerate(options):
#                         rating = j + 1
#                         with cols[j]:
#                             is_selected = current_response == rating
#                             btn_label = f"{rating} - {option}" if len(option) < 20 else f"{rating}"
#                             if st.button(
#                                 btn_label,
#                                 key=f"{key}_{rating}",
#                                 help=option if len(option) >= 20 else None,
#                                 type="primary" if is_selected else "secondary"
#                             ):
#                                 st.session_state.responses[key] = rating
#                                 st.rerun()
    
#     # Submit button
#     st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
#     col1, col2, col3 = st.columns([1, 2, 1])
#     with col2:
#         if st.button("Generate Readiness Report", 
#                      type="primary", 
#                      disabled=answered < total_questions,
#                      use_container_width=True):
#             st.session_state.domain_scores = calculate_domain_scores()
#             st.session_state.overall_score = calculate_overall_score(st.session_state.domain_scores)
#             st.session_state.report_generated = True
#             st.rerun()

# def get_domain_description(domain):
#     descriptions = {
#         "AI Readiness": "Assesses foundational elements including data infrastructure, talent readiness, and strategic alignment necessary for AI implementation.",
#         "AI Use Cases & Risks": "Evaluates how effectively AI projects are selected, managed, and monitored for risks including bias, privacy, and ethical concerns.",
#         "AI Development & MLOps": "Measures technical implementation maturity including development practices, deployment automation, and operational processes.",
#         "AI Governance": "Examines frameworks, policies, and controls ensuring responsible and accountable AI development and deployment.",
#         "AI Security": "Assesses security measures protecting AI systems from vulnerabilities, attacks, and data breaches.",
#         "AI Compliance": "Evaluates adherence to regulatory requirements, standards, and industry best practices."
#     }
#     return descriptions.get(domain, "Domain assessment")

# # Report Page
# def show_report():
#     apply_custom_styles()
    
#     # Header
#     st.markdown("""
#     <div class="card">
#         <div style="text-align: center;">
#             <h1 style="border-bottom: none; padding-bottom: 0; color: #2c3e50;">📊 AI Readiness Report</h1>
#             <p style="font-size: 1.1rem; color: #4e79a7; margin-top: 0;">Comprehensive assessment of your organization's AI maturity</p>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Overall Score
#     maturity = get_maturity_level(st.session_state.overall_score)
    
#     st.markdown("""
#     <div class="metric-container">
#         <div style="text-align: center; margin-bottom: 1.5rem;">
#             <h2>Overall AI Maturity Score</h2>
#         </div>
        
#         <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem;">
#             <div>
#                 <div class="metric-value" style="color: {color};">{score:.1f}/5.0</div>
#                 <div class="metric-label">Composite Score</div>
                
#                 <div style="display: flex; align-items: center; justify-content: center; margin-top: 1.5rem;">
#                     <div style="font-size: 2rem; margin-right: 0.5rem;">{icon}</div>
#                     <div>
#                         <div style="font-size: 1.25rem; font-weight: 600; color: {color};">{label}</div>
#                         <div style="font-size: 0.9rem; color: #7f8c8d;">Maturity Level</div>
#                     </div>
#                 </div>
#             </div>
            
#             <div>
#                 <div style="height: 200px;">
#     """.format(score=st.session_state.overall_score, 
#                color=maturity["color"],
#                icon=maturity["icon"],
#                label=maturity["label"]), unsafe_allow_html=True)
    
#     # Gauge chart
#     fig = go.Figure(go.Indicator(
#         mode="gauge+number",
#         value=st.session_state.overall_score,
#         domain={'x': [0, 1], 'y': [0, 1]},
#         gauge={
#             'axis': {'range': [0, 5], 'tickwidth': 1, 'tickcolor': "darkblue"},
#             'bar': {'color': maturity["color"]},
#             'steps': [
#                 {'range': [0, 1.5], 'color': "#f0f0f0"},
#                 {'range': [1.5, 2.5], 'color': "#f8f0e0"},
#                 {'range': [2.5, 3.5], 'color': "#f8f8e0"},
#                 {'range': [3.5, 4.5], 'color': "#e0f0e0"},
#                 {'range': [4.5, 5], 'color': "#e0e8f0"}
#             ],
#             'threshold': {
#                 'line': {'color': "black", 'width': 3},
#                 'thickness': 0.8,
#                 'value': st.session_state.overall_score
#             }
#         }
#     ))
    
#     fig.update_layout(
#         height=200,
#         margin=dict(l=20, r=20, t=30, b=10),
#         font=dict(size=12)
#     )
    
#     st.plotly_chart(fig, use_container_width=True)
    
#     st.markdown("""
#                 </div>
#             </div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Domain Performance
#     st.markdown("""
#     <div class="card">
#         <h2>Domain Performance</h2>
#         <p>Detailed assessment across key AI capability domains</p>
#     """, unsafe_allow_html=True)
    
#     # Radar chart
#     categories = list(st.session_state.domain_scores.keys())
#     scores = [st.session_state.domain_scores[cat]['raw'] for cat in categories]
#     colors = [DOMAINS[cat]['color'] for cat in categories]
    
#     fig = go.Figure()
    
#     fig.add_trace(go.Scatterpolar(
#         r=scores,
#         theta=categories,
#         fill='toself',
#         name='Your Scores',
#         line=dict(color='#4e79a7', width=2),
#         fillcolor='rgba(78, 121, 167, 0.2)'
#     ))
    
#     # Add benchmark line (industry average simulation)
#     fig.add_trace(go.Scatterpolar(
#         r=[2.8, 3.2, 2.5, 2.6, 3.0, 2.7],
#         theta=categories,
#         name='Industry Avg',
#         line=dict(color='#f28e2c', dash='dash')
#     ))
    
#     fig.update_layout(
#         polar=dict(
#             radialaxis=dict(
#                 visible=True,
#                 range=[0, 5]
#             )),
#         showlegend=True,
#         legend=dict(
#             orientation="h",
#             yanchor="bottom",
#             y=1.02,
#             xanchor="center",
#             x=0.5
#         ),
#         height=400,
#         margin=dict(l=50, r=50, t=50, b=50)
#     )
    
#     st.plotly_chart(fig, use_container_width=True)
    
#     # Detailed domain scores
#     st.markdown("<h3 style='margin-top: 1.5rem;'>Detailed Scores</h3>", unsafe_allow_html=True)
    
#     for domain, score_data in st.session_state.domain_scores.items():
#         progress = score_data["raw"] / 5
#         completed = score_data["completed"]
#         total = score_data["total"]
        
#         st.markdown(f"""
#         <div class="card">
#             <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
#                 <div style="display: flex; align-items: center;">
#                     <div style="width: 12px; height: 12px; background-color: {score_data['color']}; 
#                                 border-radius: 50%; margin-right: 10px;"></div>
#                     <h3 style="margin: 0;">{domain}</h3>
#                 </div>
#                 <div style="font-size: 1.25rem; font-weight: 600; color: {score_data['color']};">{score_data['raw']:.1f}/5.0</div>
#             </div>
            
#             <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
#                 <div>Progress</div>
#                 <div>{completed}/{total} questions answered</div>
#             </div>
            
#             <div style="height: 8px; background-color: #e0e0e0; border-radius: 4px; margin-bottom: 1.5rem;">
#                 <div style="height: 100%; width: {progress*100}%; background-color: {score_data['color']}; border-radius: 4px;"></div>
#             </div>
            
#             <div style="margin-top: 1rem;">
#                 <h4>Recommendations</h4>
#         """, unsafe_allow_html=True)
        
#         # Get recommendations
#         rec_data = get_domain_recommendations(domain, score_data["raw"])
        
#         st.markdown(f"""
#         <div style="background-color: #f8f9fa; padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem;">
#             <strong>Priority:</strong> <span style="color: {maturity['color']};">{rec_data['priority']}</span>
#         </div>
#         """, unsafe_allow_html=True)
        
#         for rec in rec_data["recommendations"]:
#             st.markdown(f"""
#             <div class="recommendation-card">
#                 <div class="recommendation-title">
#                     <div class="recommendation-icon">•</div>
#                     <div>{rec}</div>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)
        
#         st.markdown("</div></div>", unsafe_allow_html=True)
    
#     st.markdown("</div>", unsafe_allow_html=True)  # Close card
    
#     # Action Plan
#     st.markdown("""
#     <div class="card">
#         <h2>Next Steps & Action Plan</h2>
#         <p>Prioritized roadmap for improving your AI maturity</p>
        
#         <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.5rem; margin-top: 1.5rem;">
#             <div>
#                 <h3 style="color: #e15759;">🛠️ Immediate Actions (0-3 months)</h3>
#                 <ul style="padding-left: 1.5rem;">
#                     <li>Conduct AI security vulnerability assessment</li>
#                     <li>Establish data governance framework</li>
#                     <li>Create AI ethics review committee</li>
#                 </ul>
#             </div>
            
#             <div>
#                 <h3 style="color: #f28e2c;">📈 Short-Term Initiatives (3-6 months)</h3>
#                 <ul style="padding-left: 1.5rem;">
#                     <li>Implement model monitoring system</li>
#                     <li>Develop ROI tracking methodology</li>
#                     <li>Launch AI talent development program</li>
#                 </ul>
#             </div>
            
#             <div>
#                 <h3 style="color: #4e79a7;">🚀 Strategic Initiatives (6-12+ months)</h3>
#                 <ul style="padding-left: 1.5rem;">
#                     <li>Build enterprise MLOps platform</li>
#                     <li>Implement AI governance framework</li>
#                     <li>Develop GenAI integration strategy</li>
#                 </ul>
#             </div>
#         </div>
        
#         <div style="margin-top: 2rem; text-align: center;">
#             <button style="background: linear-gradient(to right, #4e79a7, #76b7b2); 
#                         color: white; border: none; border-radius: 8px; padding: 0.8rem 2rem; 
#                         font-size: 1.1rem; font-weight: 600; cursor: pointer;">
#                 Download Full Report (PDF)
#             </button>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Retake button
#     st.markdown("<div style='margin-top: 1.5rem; text-align: center;'>", unsafe_allow_html=True)
#     if st.button("Retake Assessment", type="primary"):
#         st.session_state.responses = {}
#         st.session_state.report_generated = False
#         st.rerun()

# # Main app
# def main():
#     if not st.session_state.report_generated:
#         show_assessment()
#     else:
#         show_report()

# if __name__ == "__main__":
#     st.set_page_config(
#         page_title="AI Readiness Assessment",
#         page_icon="🤖",
#         layout="wide",
#         initial_sidebar_state="expanded"
#     )
#     main()


import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

# Domain configuration with all questions
DOMAINS = {
    "AI Readiness": {
        "weight": 0.15,
        "color": "#4e79a7",
        "questions": [
            ("Data Integration Maturity", "How many data sources are integrated?"),
            ("Data Quality Index", "% of data assets with quality metrics"),
            ("Cloud Infrastructure Score", "% of AI workloads on cloud"),
            ("AI Talent Ratio", "FTEs with AI certs per 100 employees"),
            ("Policy Coverage", "% of AI domains covered by policies"),
            ("Budget Allocation", "AI budget as % of IT budget"),
            ("Leadership Engagement", "C-suite AI reviews per quarter"),
            ("Stakeholder Alignment", "Depts with AI KPIs in reviews")
        ],
        "options": [
            ["<3 sources", "3-5 sources", "6-10 sources", "11-20 sources", ">20 sources"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
            ["0", "0.1-0.5", "0.6-1.0", "1.1-2.0", ">2.0"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-1%", "1.1-3%", "3.1-5%", "5.1-8%", ">8%"],
            ["0", "1", "2", "3", "4+"],
            ["0", "1", "2", "3", "4+"]
        ]
    },
    "AI Use Cases & Risks": {
        "weight": 0.20,
        "color": "#f28e2c",
        "questions": [
            ("Use Case ROI Tracking", "% projects with ROI metrics"),
            ("Bias Testing Frequency", "Model validations per year"),
            ("Explainability Coverage", "% models with explainability reports"),
            ("Privacy Impact Assessments", "% projects with completed PIAs"),
            ("Risk Quantification", "Models with risk scores"),
            ("Failure Scenario Planning", "Documented failure modes per system"),
            ("Ethical Review Cadence", "Days between ethics reviews"),
            ("User Impact Analysis", "% use cases with impact assessments")
        ],
        "options": [
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0", "1", "2", "3-4", "5+"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0", "1-3", "4-5", "6-7", "8+"],
            ["Never", ">180 days", "90-180 days", "30-89 days", "<30 days"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"]
        ]
    },
    "AI Development & MLOps": {
        "weight": 0.25,
        "color": "#e15759",
        "questions": [
            ("MLOps Automation", "CI/CD pipeline coverage"),
            ("LLM Development", "Production LLM applications"),
            ("GenAI Integration", "Business functions using GenAI"),
            ("Model Refresh Rate", "Days between model retraining"),
            ("API Security", "% APIs with auth + rate limiting"),
            ("Monitoring Coverage", "% models with monitoring"),
            ("Feature Store Utilization", "% models using centralized features"),
            ("Experiment Tracking", "% projects using experiment trackers"),
            ("Containerization", "% AI workloads in containers"),
            ("Technical Debt Ratio", "% code covered by automated tests")
        ],
        "options": [
            ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
            ["0", "1", "2-3", "4-5", "6+"],
            ["0", "1", "2", "3", "4+"],
            [">365", "180-365", "90-179", "30-89", "<30"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"]
        ]
    },
    "AI Governance": {
        "weight": 0.15,
        "color": "#76b7b2",
        "questions": [
            ("Framework Adoption", "ISO 42001/NIST implementation"),
            ("Model Documentation", "% models with complete model cards"),
            ("Approval Automation", "% deployments with automated checks"),
            ("Audit Trail Completeness", "Days of logs retained"),
            ("Policy Enforcement", "% systems with automated controls"),
            ("Stakeholder Transparency", "Documentation accessibility"),
            ("Change Management", "% changes with impact assessments"),
            ("Governance Coverage", "Lifecycle stages under governance")
        ],
        "options": [
            ["None", "Planning", "Partial", "Major components", "Fully implemented"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
            ["0", "1-30", "31-90", "91-365", ">365"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["No access", "Limited internal", "Full internal", "Limited external", "Full external"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-1 stage", "2 stages", "3 stages", "4 stages", "All 5+ stages"]
        ]
    },
    "AI Security": {
        "weight": 0.15,
        "color": "#59a14f",
        "questions": [
            ("Vulnerability Frequency", "Critical flaws per 10 models"),
            ("Red Team Cadence", "Days between penetration tests"),
            ("Adversarial Robustness", "% models tested against attacks"),
            ("API Protection", "% endpoints with WAF/IPS"),
            ("Data Poisoning Defenses", "Models with data lineage"),
            ("LLM Security", "GenAI systems with injection controls"),
            ("SBOM Coverage", "% components with SBOM"),
            ("Mean Time to Remediate", "Days to fix vulnerabilities")
        ],
        "options": [
            [">5", "4-5", "3", "2", "0-1"],
            ["Never", ">365", "180-365", "90-179", "<90"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            [">90", "60-90", "30-59", "15-29", "<14"]
        ]
    },
    "AI Compliance": {
        "weight": 0.10,
        "color": "#edc949",
        "questions": [
            ("Regulatory Coverage", "AI regulations mapped"),
            ("Audit Readiness", "Days to produce evidence"),
            ("DPIA Completion", "% high-risk systems with DPIAs"),
            ("Cross-border Compliance", "Data sovereignty implemented"),
            ("Consent Management", "% systems with consent tracking"),
            ("Training Effectiveness", "% training completion rate"),
            ("Certification Status", "Months since last audit"),
            ("Compliance Automation", "% controls monitored automatically")
        ],
        "options": [
            ["0", "1", "2", "3", "4+"],
            [">30", "21-30", "11-20", "5-10", "<4"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0%", "1-25%", "26-50%", "51-75%", "76-100%"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"],
            ["0-60%", "61-70%", "71-80%", "81-90%", "91-100%"],
            ["Never", ">24 months", "13-24 months", "7-12 months", "<6 months"],
            ["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"]
        ]
    }
}

# Initialize session state
if 'responses' not in st.session_state:
    st.session_state.responses = {}
if 'domain_scores' not in st.session_state:
    st.session_state.domain_scores = {}
if 'overall_score' not in st.session_state:
    st.session_state.overall_score = 0
if 'report_generated' not in st.session_state:
    st.session_state.report_generated = False

# Apply custom styling
def apply_custom_styles():
    st.markdown("""
    <style>
    /* Main container */
    .main {
        max-width: 1000px;
        padding: 2rem 1.5rem;
    }
    
    /* Headers */
    h1 {
        color: #2c3e50;
        border-bottom: 3px solid #4e79a7;
        padding-bottom: 10px;
        margin-top: 0;
    }
    
    h2 {
        color: #2c3e50;
        border-bottom: 2px solid #76b7b2;
        padding-bottom: 8px;
        margin-top: 1.5rem;
    }
    
    /* Cards */
    .card {
        background-color: white;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        transition: transform 0.3s, box-shadow 0.3s;
    }
    
    .card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 16px rgba(0,0,0,0.12);
    }
    
    /* Buttons */
    .stButton>button {
        border-radius: 8px;
        font-weight: 600;
        padding: 0.7rem 1.5rem;
        transition: all 0.3s;
        border: none !important;
    }
    
    .stButton>button:focus {
        box-shadow: 0 0 0 0.2rem rgba(78, 121, 167, 0.25);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    /* Progress bar */
    .stProgress > div > div > div {
        background-color: #4e79a7;
    }
    
    /* Questions */
    .question-container {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        border-left: 4px solid #4e79a7;
    }
    
    .question-title {
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.25rem;
        color: #2c3e50;
    }
    
    .question-description {
        font-size: 0.9rem;
        color: #7f8c8d;
        margin-bottom: 1rem;
    }
    
    .option-btn {
        width: 100%;
        margin: 0.25rem 0;
        text-align: left;
        padding: 0.75rem;
        border-radius: 8px;
        background-color: white;
        border: 1px solid #e0e0e0;
        transition: all 0.2s;
    }
    
    .option-btn:hover {
        background-color: #e9f7fe;
        border-color: #4e79a7;
    }
    
    .option-btn.selected {
        background-color: #e9f7fe;
        border: 2px solid #4e79a7;
        font-weight: 600;
    }
    
    /* Domain headers */
    .domain-header {
        display: flex;
        align-items: center;
        padding: 0.75rem 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        color: white;
    }
    
    .domain-icon {
        font-size: 1.5rem;
        margin-right: 0.75rem;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding: 0 20px;
        border-radius: 8px !important;
        background-color: #e0e0e0 !important;
        transition: all 0.3s !important;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #4e79a7 !important;
        color: white !important;
    }
    
    /* Metric cards */
    .metric-container {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2c3e50;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .metric-label {
        font-size: 1rem;
        color: #7f8c8d;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    /* Recommendation cards */
    .recommendation-card {
        background-color: #f8f9fa;
        border-left: 4px solid #4e79a7;
        border-radius: 8px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        transition: transform 0.3s;
    }
    
    .recommendation-card:hover {
        transform: translateX(5px);
    }
    
    .recommendation-title {
        display: flex;
        align-items: center;
        margin-bottom: 0.75rem;
    }
    
    .recommendation-icon {
        font-size: 1.25rem;
        margin-right: 0.5rem;
        color: #4e79a7;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .main {
            padding: 1rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            padding: 0 10px;
            font-size: 0.9rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)

# Helper functions
def get_all_questions():
    questions = []
    for domain, data in DOMAINS.items():
        for i, (q, desc) in enumerate(data["questions"]):
            questions.append((domain, q, desc, i))
    return questions

def calculate_domain_scores():
    domain_scores = {}
    for domain, data in DOMAINS.items():
        responses = []
        for i, (q, desc) in enumerate(data["questions"]):
            key = f"{domain}_{q}_{i}"
            if key in st.session_state.responses:
                responses.append(st.session_state.responses[key])
        
        if responses:
            raw_score = sum(responses) / len(responses)
            weighted_score = raw_score * data["weight"]
            domain_scores[domain] = {
                "raw": raw_score,
                "weighted": weighted_score,
                "max": 5 * data["weight"],
                "color": data["color"],
                "completed": len(responses),
                "total": len(data["questions"])
            }
    return domain_scores

def calculate_overall_score(domain_scores):
    weighted_sum = sum([d["weighted"] for d in domain_scores.values()])
    weights_sum = sum([DOMAINS[domain]["weight"] for domain in domain_scores])
    return weighted_sum / weights_sum if weights_sum > 0 else 0

def get_maturity_level(score):
    levels = [
        {"min": 0, "max": 1.4, "label": "Ad-hoc", "color": "#e15759", "icon": "⚠️"},
        {"min": 1.5, "max": 2.4, "label": "Emerging", "color": "#f28e2c", "icon": "🌱"},
        {"min": 2.5, "max": 3.4, "label": "Developing", "color": "#edc949", "icon": "🚧"},
        {"min": 3.5, "max": 4.4, "label": "Advanced", "color": "#59a14f", "icon": "🚀"},
        {"min": 4.5, "max": 5.0, "label": "Transformative", "color": "#4e79a7", "icon": "🏆"}
    ]
    
    for level in levels:
        if level["min"] <= score <= level["max"]:
            return level
    return levels[0]

def get_domain_recommendations(domain, score):
    recommendations = {
        "AI Readiness": [
            "Establish data governance framework",
            "Develop cloud migration strategy",
            "Launch AI talent development program"
        ],
        "AI Use Cases & Risks": [
            "Implement bias testing framework",
            "Develop ROI tracking methodology",
            "Create ethical review process"
        ],
        "AI Development & MLOps": [
            "Build MLOps pipeline",
            "Implement model monitoring system",
            "Create feature store infrastructure"
        ],
        "AI Governance": [
            "Adopt AI governance framework (e.g., ISO 42001)",
            "Automate compliance checks",
            "Implement model documentation standards"
        ],
        "AI Security": [
            "Conduct security vulnerability assessment",
            "Implement adversarial testing",
            "Create incident response plan"
        ],
        "AI Compliance": [
            "Map regulatory requirements",
            "Implement consent management system",
            "Develop audit trail system"
        ]
    }
    
    priority = "Critical" if score < 2 else "High" if score < 3 else "Medium" if score < 4 else "Low"
    
    return {
        "priority": priority,
        "recommendations": recommendations.get(domain, [])
    }

def create_maturity_gauge(score):
    """Create a custom maturity gauge visualization with Matplotlib"""
    fig, ax = plt.subplots(figsize=(8, 4))
    fig.patch.set_alpha(0.0)  # Transparent background
    ax.set_facecolor('none')  # Transparent background
    
    # Define gauge parameters
    min_val, max_val = 0, 5
    center = (max_val - min_val) / 2
    value = score
    
    # Create gauge background with color segments
    segments = [
        (0, 1.5, "#e15759"),   # Ad-hoc
        (1.5, 2.5, "#f28e2c"), # Emerging
        (2.5, 3.5, "#edc949"), # Developing
        (3.5, 4.5, "#59a14f"), # Advanced
        (4.5, 5, "#4e79a7")    # Transformative
    ]
    
    for start, end, color in segments:
        ax.barh(0, end - start, left=start, height=0.3, color=color, alpha=0.3)
    
    # Add needle indicator
    ax.plot([value, value], [-0.2, 0.2], color='#2c3e50', linewidth=3, solid_capstyle='round')
    
    # Add center circle
    ax.plot(value, 0, 'o', markersize=10, color='#2c3e50')
    
    # Add value text
    ax.text(value, 0.4, f"{score:.1f}", 
            ha='center', va='center', 
            fontsize=14, fontweight='bold', color='#2c3e50')
    
    # Add labels
    labels = ["Ad-hoc", "Emerging", "Developing", "Advanced", "Transformative"]
    positions = [0.75, 2.0, 3.0, 4.0, 4.75]
    
    for pos, label in zip(positions, labels):
        ax.text(pos, -0.4, label, ha='center', fontsize=10, color='#2c3e50')
    
    # Customize plot
    ax.set_xlim(min_val, max_val)
    ax.set_ylim(-0.6, 0.6)
    ax.axis('off')
    ax.set_title('Maturity Level', fontsize=12, pad=20, color='#2c3e50')
    
    return fig

def create_domain_comparison_chart(domain_scores):
    """Create horizontal bar chart comparing domain scores with industry average"""
    domains = list(domain_scores.keys())
    our_scores = [domain_scores[d]['raw'] for d in domains]
    industry_avg = [2.8, 3.2, 2.5, 2.6, 3.0, 2.7]  # Simulated industry averages
    colors = [DOMAINS[d]['color'] for d in domains]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_alpha(0.0)  # Transparent background
    ax.set_facecolor('none')  # Transparent background
    
    # Set positions and width
    y = np.arange(len(domains))
    width = 0.35
    
    # Create bars
    rects1 = ax.barh(y - width/2, our_scores, width, label='Your Score', color=colors)
    rects2 = ax.barh(y + width/2, industry_avg, width, label='Industry Avg', color='#f28e2c', alpha=0.7)
    
    # Add data labels
    for i, rect in enumerate(rects1):
        ax.text(rect.get_width() + 0.1, rect.get_y() + rect.get_height()/2,
                f'{our_scores[i]:.1f}', ha='left', va='center', fontsize=10)
    
    for i, rect in enumerate(rects2):
        ax.text(rect.get_width() + 0.1, rect.get_y() + rect.get_height()/2,
                f'{industry_avg[i]:.1f}', ha='left', va='center', fontsize=10)
    
    # Customize plot
    ax.set_yticks(y)
    ax.set_yticklabels(domains, fontsize=11)
    ax.set_xlabel('Score (0-5)', fontsize=11)
    ax.set_xlim(0, 5.5)
    ax.legend(fontsize=10, loc='lower right')
    ax.set_title('Domain Scores Comparison', fontsize=14, pad=15, color='#2c3e50')
    
    # Add grid
    ax.grid(axis='x', linestyle='--', alpha=0.3)
    
    return fig

# Assessment Page
def show_assessment():
    apply_custom_styles()
    
    # Header
    st.markdown("""
    <div class="card">
        <div style="text-align: center;">
            <h1 style="border-bottom: none; padding-bottom: 0; color: #2c3e50;">🚀 AI Readiness Assessment</h1>
            <p style="font-size: 1.1rem; color: #4e79a7; margin-top: 0;">Measure your organization's AI maturity across critical domains</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Progress bar
    total_questions = sum(len(data["questions"]) for data in DOMAINS.values())
    answered = len(st.session_state.responses)
    progress = answered / total_questions if total_questions > 0 else 0
    
    st.markdown(f"""
    <div style="margin-bottom: 1.5rem;">
        <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
            <span>Assessment Progress</span>
            <span><strong>{answered}/{total_questions}</strong> ({progress*100:.0f}%)</span>
        </div>
        <div style="height: 10px; background-color: #e0e0e0; border-radius: 5px; overflow: hidden;">
            <div style="height: 100%; width: {progress*100}%; background-color: #4e79a7; border-radius: 5px;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Domain tabs
    tabs = st.tabs(list(DOMAINS.keys()))
    
    for idx, (domain, data) in enumerate(DOMAINS.items()):
        with tabs[idx]:
            st.markdown(f"""
            <div class="domain-header" style="background-color: {data['color']}">
                <div class="domain-icon">{"🔹" if idx == 0 else "🔸" if idx == 1 else "🔶" if idx == 2 else "🔷" if idx == 3 else "🔷" if idx == 4 else "🔶"}</div>
                <h2 style="color: white; margin: 0;">{domain}</h2>
                <div style="margin-left: auto; background-color: rgba(255,255,255,0.2); padding: 0.25rem 0.75rem; border-radius: 20px;">
                    Weight: {data['weight']*100}%
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"<p style='margin-bottom: 1.5rem;'>{get_domain_description(domain)}</p>", unsafe_allow_html=True)
            
            # Questions
            for i, ((question, description), options) in enumerate(zip(data["questions"], data["options"])):
                key = f"{domain}_{question}_{i}"
                current_response = st.session_state.responses.get(key, 0)
                
                with st.container():
                    st.markdown(f"""
                    <div class="question-container">
                        <div class="question-title">Q{i+1}: {question}</div>
                        <div class="question-description">{description}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Create columns for options
                    cols = st.columns(5)
                    for j, option in enumerate(options):
                        rating = j + 1
                        with cols[j]:
                            is_selected = current_response == rating
                            btn_label = f"{rating} - {option}" if len(option) < 20 else f"{rating}"
                            if st.button(
                                btn_label,
                                key=f"{key}_{rating}",
                                help=option if len(option) >= 20 else None,
                                type="primary" if is_selected else "secondary"
                            ):
                                st.session_state.responses[key] = rating
                                st.rerun()
    
    # Submit button
    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Generate Readiness Report", 
                     type="primary", 
                     disabled=answered < total_questions,
                     use_container_width=True):
            st.session_state.domain_scores = calculate_domain_scores()
            st.session_state.overall_score = calculate_overall_score(st.session_state.domain_scores)
            st.session_state.report_generated = True
            st.rerun()

def get_domain_description(domain):
    descriptions = {
        "AI Readiness": "Assesses foundational elements including data infrastructure, talent readiness, and strategic alignment necessary for AI implementation.",
        "AI Use Cases & Risks": "Evaluates how effectively AI projects are selected, managed, and monitored for risks including bias, privacy, and ethical concerns.",
        "AI Development & MLOps": "Measures technical implementation maturity including development practices, deployment automation, and operational processes.",
        "AI Governance": "Examines frameworks, policies, and controls ensuring responsible and accountable AI development and deployment.",
        "AI Security": "Assesses security measures protecting AI systems from vulnerabilities, attacks, and data breaches.",
        "AI Compliance": "Evaluates adherence to regulatory requirements, standards, and industry best practices."
    }
    return descriptions.get(domain, "Domain assessment")

# # Report Page
# def show_report():
#     apply_custom_styles()
    
#     # Header
#     st.markdown("""
#     <div class="card">
#         <div style="text-align: center;">
#             <h1 style="border-bottom: none; padding-bottom: 0; color: #2c3e50;">📊 AI Readiness Report</h1>
#             <p style="font-size: 1.1rem; color: #4e79a7; margin-top: 0;">Comprehensive assessment of your organization's AI maturity</p>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Overall Score
#     maturity = get_maturity_level(st.session_state.overall_score)
    
#     st.markdown("""
#     <div class="metric-container">
#         <div style="text-align: center; margin-bottom: 1.5rem;">
#             <h2>Overall AI Maturity Score</h2>
#         </div>
        
#         <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem;">
#             <div>
#                 <div class="metric-value" style="color: {color};">{score:.1f}/5.0</div>
#                 <div class="metric-label">Composite Score</div>
                
#                 <div style="display: flex; align-items: center; justify-content: center; margin-top: 1.5rem;">
#                     <div style="font-size: 2rem; margin-right: 0.5rem;">{icon}</div>
#                     <div>
#                         <div style="font-size: 1.25rem; font-weight: 600; color: {color};">{label}</div>
#                         <div style="font-size: 0.9rem; color: #7f8c8d;">Maturity Level</div>
#                     </div>
#                 </div>
#             </div>
            
#             <div>
#                 <div style="display: flex; justify-content: center; align-items: center; height: 100%;">
#     """.format(score=st.session_state.overall_score, 
#                color=maturity["color"],
#                icon=maturity["icon"],
#                label=maturity["label"]), unsafe_allow_html=True)
    
#     # Create and display maturity gauge
#     gauge_fig = create_maturity_gauge(st.session_state.overall_score)
#     st.pyplot(gauge_fig, transparent=True)
    
#     st.markdown("""
#                 </div>
#             </div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Domain Performance
#     st.markdown("""
#     <div class="card">
#         <h2>Domain Performance</h2>
#         <p>Detailed assessment across key AI capability domains</p>
#     """, unsafe_allow_html=True)
    
#     # Create and display domain comparison chart
#     comparison_fig = create_domain_comparison_chart(st.session_state.domain_scores)
#     st.pyplot(comparison_fig, transparent=True)
    
#     # Detailed domain scores
#     st.markdown("<h3 style='margin-top: 1.5rem;'>Detailed Scores</h3>", unsafe_allow_html=True)
    
#     for domain, score_data in st.session_state.domain_scores.items():
#         progress = score_data["raw"] / 5
#         completed = score_data["completed"]
#         total = score_data["total"]
        
#         st.markdown(f"""
#         <div class="card">
#             <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
#                 <div style="display: flex; align-items: center;">
#                     <div style="width: 12px; height: 12px; background-color: {score_data['color']}; 
#                                 border-radius: 50%; margin-right: 10px;"></div>
#                     <h3 style="margin: 0;">{domain}</h3>
#                 </div>
#                 <div style="font-size: 1.25rem; font-weight: 600; color: {score_data['color']};">{score_data['raw']:.1f}/5.0</div>
#             </div>
            
#             <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
#                 <div>Progress</div>
#                 <div>{completed}/{total} questions answered</div>
#             </div>
            
#             <div style="height: 8px; background-color: #e0e0e0; border-radius: 4px; margin-bottom: 1.5rem;">
#                 <div style="height: 100%; width: {progress*100}%; background-color: {score_data['color']}; border-radius: 4px;"></div>
#             </div>
            
#             <div style="margin-top: 1rem;">
#                 <h4>Recommendations</h4>
#         """, unsafe_allow_html=True)
        
#         # Get recommendations
#         rec_data = get_domain_recommendations(domain, score_data["raw"])
        
#         st.markdown(f"""
#         <div style="background-color: #f8f9fa; padding: 0.75rem; border-radius: 8px; margin-bottom: 1rem;">
#             <strong>Priority:</strong> <span style="color: {maturity['color']};">{rec_data['priority']}</span>
#         </div>
#         """, unsafe_allow_html=True)
        
#         for rec in rec_data["recommendations"]:
#             st.markdown(f"""
#             <div class="recommendation-card">
#                 <div class="recommendation-title">
#                     <div class="recommendation-icon">•</div>
#                     <div>{rec}</div>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)
        
#         st.markdown("</div></div>", unsafe_allow_html=True)
    
#     st.markdown("</div>", unsafe_allow_html=True)  # Close card
    
#     # Action Plan
#     st.markdown("""
#     <div class="card">
#         <h2>Next Steps & Action Plan</h2>
#         <p>Prioritized roadmap for improving your AI maturity</p>
        
#         <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.5rem; margin-top: 1.5rem;">
#             <div>
#                 <h3 style="color: #e15759;">🛠️ Immediate Actions (0-3 months)</h3>
#                 <ul style="padding-left: 1.5rem;">
#                     <li>Conduct AI security vulnerability assessment</li>
#                     <li>Establish data governance framework</li>
#                     <li>Create AI ethics review committee</li>
#                 </ul>
#             </div>
            
#             <div>
#                 <h3 style="color: #f28e2c;">📈 Short-Term Initiatives (3-6 months)</h3>
#                 <ul style="padding-left: 1.5rem;">
#                     <li>Implement model monitoring system</li>
#                     <li>Develop ROI tracking methodology</li>
#                     <li>Launch AI talent development program</li>
#                 </ul>
#             </div>
            
#             <div>
#                 <h3 style="color: #4e79a7;">🚀 Strategic Initiatives (6-12+ months)</h3>
#                 <ul style="padding-left: 1.5rem;">
#                     <li>Build enterprise MLOps platform</li>
#                     <li>Implement AI governance framework</li>
#                     <li>Develop GenAI integration strategy</li>
#                 </ul>
#             </div>
#         </div>
        
#         <div style="margin-top: 2rem; text-align: center;">
#             <button style="background: linear-gradient(to right, #4e79a7, #76b7b2); 
#                         color: white; border: none; border-radius: 8px; padding: 0.8rem 2rem; 
#                         font-size: 1.1rem; font-weight: 600; cursor: pointer;">
#                 Download Full Report (PDF)
#             </button>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Retake button
#     st.markdown("<div style='margin-top: 1.5rem; text-align: center;'>", unsafe_allow_html=True)
#     if st.button("Retake Assessment", type="primary"):
#         st.session_state.responses = {}
#         st.session_state.report_generated = False
#         st.rerun()
def show_report():
    apply_custom_styles()
    
    # Header
    st.header("📊 AI Readiness Report")
    st.subheader("Comprehensive assessment of your organization's AI maturity")
    st.divider()

    # Overall Score
    st.header("Overall AI Maturity Score")
    maturity = get_maturity_level(st.session_state.overall_score)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.metric(label="Composite Score", 
                  value=f"{st.session_state.overall_score:.1f}/5.0",
                  delta=f"{maturity['label']} Maturity")
        st.markdown(f"<div style='text-align: center; margin-top: 20px;'>"
                    f"<span style='font-size: 3rem;'>{maturity['icon']}</span><br>"
                    f"<span style='font-size: 1.5rem; color: {maturity['color']};'>{maturity['label']}</span><br>"
                    f"<span style='color: #7f8c8d;'>Maturity Level</span>"
                    f"</div>", unsafe_allow_html=True)
    
    with col2:
        # Create a simple gauge with Matplotlib
        fig, ax = plt.subplots(figsize=(6, 3))
        ax.set_facecolor('none')
        fig.set_facecolor('none')
        
        # Create gauge background
        levels = ["Ad-hoc", "Emerging", "Developing", "Advanced", "Transformative"]
        level_colors = ["#e15759", "#f28e2c", "#edc949", "#59a14f", "#4e79a7"]
        
        for i in range(len(levels)):
            ax.barh(0, 1, left=i, height=0.3, color=level_colors[i], alpha=0.3)
            ax.text(i + 0.5, -0.3, levels[i], ha='center', fontsize=9)
        
        # Add needle
        score = st.session_state.overall_score
        ax.plot([score, score], [-0.15, 0.15], color='#2c3e50', linewidth=3)
        ax.plot(score, 0, 'o', markersize=10, color='#2c3e50')
        ax.text(score, 0.25, f"{score:.1f}", ha='center', fontsize=14, fontweight='bold')
        
        ax.set_xlim(0, 5)
        ax.set_ylim(-0.5, 0.5)
        ax.axis('off')
        ax.set_title('Maturity Level', fontsize=12, pad=10)
        
        st.pyplot(fig, transparent=True)
    
    st.divider()
    
    # Domain Performance
    st.header("Domain Performance")
    st.caption("Detailed assessment across key AI capability domains")
    
    # Create domain comparison with Streamlit columns
    st.subheader("Domain Scores Comparison")
    for domain, score_data in st.session_state.domain_scores.items():
        industry_avg = {
            "AI Readiness": 2.8,
            "AI Use Cases & Risks": 3.2,
            "AI Development & MLOps": 2.5,
            "AI Governance": 2.6,
            "AI Security": 3.0,
            "AI Compliance": 2.7
        }.get(domain, 3.0)
        
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown(f"**{domain}**")
            st.caption(f"Your score: {score_data['raw']:.1f}/5.0")
            st.caption(f"Industry avg: {industry_avg:.1f}/5.0")
        
        with col2:
            your_score = score_data['raw'] / 5
            industry_score = industry_avg / 5
            
            # Create a simple bar comparison
            st.markdown(f"""
            <div style="position: relative; height: 30px; background: #f0f0f0; border-radius: 5px; margin-bottom: 20px;">
                <div style="position: absolute; height: 100%; width: {industry_score*100}%; 
                            background: #7f8c8d; opacity: 0.3; border-radius: 5px;"></div>
                <div style="position: absolute; height: 100%; width: {your_score*100}%; 
                            background: {DOMAINS[domain]['color']}; border-radius: 5px;"></div>
                <div style="position: absolute; left: {your_score*100}%; height: 100%; 
                            width: 2px; background: #2c3e50;"></div>
            </div>
            """, unsafe_allow_html=True)
    
    st.divider()
    
    # Detailed domain scores
    st.header("Detailed Scores & Recommendations")
    st.caption("Domain-specific insights and improvement suggestions")
    
    for domain, score_data in st.session_state.domain_scores.items():
        domain_color = DOMAINS[domain]['color']
        rec_data = get_domain_recommendations(domain, score_data["raw"])
        
        with st.expander(f"{domain} - {score_data['raw']:.1f}/5.0", expanded=True):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.progress(score_data['raw']/5, 
                            text=f"{score_data['completed']}/{score_data['total']} questions answered")
            with col2:
                st.metric("Priority", rec_data['priority'])
            
            st.subheader("Recommendations")
            for rec in rec_data["recommendations"]:
                st.markdown(f"- {rec}")
    
    st.divider()
    
    # Action Plan
    st.header("Next Steps & Action Plan")
    st.caption("Prioritized roadmap for improving your AI maturity")
    
    tab1, tab2, tab3 = st.tabs([
        "🛠️ Immediate Actions (0-3 months)", 
        "📈 Short-Term Initiatives (3-6 months)", 
        "🚀 Strategic Initiatives (6-12+ months)"
    ])
    
    with tab1:
        st.markdown("""
        - Conduct AI security vulnerability assessment
        - Establish data governance framework
        - Create AI ethics review committee
        """)
    
    with tab2:
        st.markdown("""
        - Implement model monitoring system
        - Develop ROI tracking methodology
        - Launch AI talent development program
        """)
    
    with tab3:
        st.markdown("""
        - Build enterprise MLOps platform
        - Implement AI governance framework
        - Develop GenAI integration strategy
        """)
    
    st.divider()
    st.button("Download Full Report (PDF)", use_container_width=True)
    st.button("Retake Assessment", type="primary", use_container_width=True)       
     

# Main app
def main():
    if not st.session_state.report_generated:
        show_assessment()
    else:
        show_report()

if __name__ == "__main__":
    st.set_page_config(
        page_title="AI Readiness Assessment",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    main()
