"""Original resume-screening question themes, converted from notebook cells."""

# Candidate-specific names from the notebook are placeholders so the public repository
# does not disclose names from private candidate resumes.
SCREENING_PROMPTS = {
    "all_candidate_names": "Provide the names of all people in the submitted resumes.",
    "candidate_technical_skills": "As an HR analyst, provide the technical skills listed in the resume for [candidate_name].",
    "candidate_college": "Provide the college name attended by [candidate_name].",
    "all_colleges": "Provide the college names of all candidates.",
    "python_candidates": "Provide the list of candidates who have Python programming skills.",
    "data_analyst_screening": "As an HR analyst, identify the skills required for a Data Analyst role and select the resumes that best match.",
    "candidate_suitable_role": "Which role is suitable for [candidate_name]'s resume? Explain the reasons.",
    "all_suitable_roles": "Which roles are suitable for each submitted resume?",
    "data_science_best_fit": "Which resumes are the best fit for a Data Science role? Explain why.",
    "candidate_resume_summary": "Act as an HR analyst and provide the key points from [candidate_name]'s resume.",
    "candidate_list": "As an HR analyst, provide the list of candidates who submitted resumes.",
    "data_scientist_suitable": "For a Data Scientist requirement, list suitable candidates and explain the reasons for each selection.",
    "data_scientist_not_suitable": "For a Data Scientist requirement, list candidates who do not appear suitable and explain the reasons.",
    "role_comparison": "Explain why [candidate_name] may appear suitable for both Data Scientist and non-Data-Scientist roles, based on the resume evidence.",
    "best_resume_interview": "Select the best-matching resume, explain the selection, and generate interview questions based on that resume.",
    "interview_questions": "Provide more than 50 interview questions based on the submitted resumes.",
    "best_and_remaining": "Identify the strongest resume for the stated role and explain why the remaining resumes are weaker matches.",
}
