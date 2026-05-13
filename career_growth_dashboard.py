import tkinter as tk
from tkinter import messagebox
import re

root = tk.Tk()
root.title("Career Growth Dashboard")
root.geometry("1000x700")
root.configure(bg="#fde6f2")

title_label = tk.Label(
    root,
    text="Career Growth Dashboard",
    font=("Montserrat", 26, "bold"),
    bg="#fde6f2",
    fg="#e75480"
)
title_label.pack(pady=15)

subtitle_label = tk.Label(
    root,
    text="Analyze job posts, compare them to your experience, and plan your application strategy.",
    font=("Montserrat", 11),
    bg="#fde6f2",
    fg="#c97ea1"
)
subtitle_label.pack(pady=2)

main_frame = tk.Frame(root, bg="#fde6f2")
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

left_frame = tk.Frame(main_frame, bg="#f9d8e7", bd=2, relief="ridge")
left_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

right_frame = tk.Frame(main_frame, bg="#f9d8e7", bd=2, relief="ridge")
right_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

job_section_label = tk.Label(
    left_frame,
    text="Job Description",
    font=("Montserrat", 16, "bold"),
    bg="#f9d8e7",
    fg="#e75480"
)
job_section_label.pack(pady=(15, 10))

job_instruction_label = tk.Label(
    left_frame,
    text="Paste the full job posting here:",
    font=("Montserrat", 10),
    bg="#f9d8e7",
    fg="#a64d79"
)
job_instruction_label.pack(anchor="w", padx=15, pady=(0, 8))

job_text = tk.Text(
    left_frame,
    width=50,
    height=18,
    wrap="word",
    font=("Montserrat", 10),
    bg="#fff7fb",
    fg="#5c4b51",
    insertbackground="#5c4b51"
)
job_text.pack(padx=15, pady=10)

profile_section_label = tk.Label(
    right_frame,
    text="My Profile",
    font=("Montserrat", 16, "bold"),
    bg="#f9d8e7",
    fg="#e75480"
)
profile_section_label.pack(pady=12)

name_frame = tk.Frame(right_frame, bg="#f9d8e7")
name_frame.pack(fill="x", padx=15, pady=(5, 8))

name_label = tk.Label(
    name_frame,
    text="Name",
    font=("Montserrat", 10, "bold"),
    bg="#f9d8e7",
    fg="#a64d79",
    width=18,
    anchor="w"
)
name_label.pack(side="left")

name_entry = tk.Entry(
    name_frame,
    width=28,
    font=("Montserrat", 10),
    bg="#fff7fb",
    fg="#5c4b51",
    insertbackground="#5c4b51"
)
name_entry.pack(side="left", padx=(10, 0))

major_frame = tk.Frame(right_frame, bg="#f9d8e7")
major_frame.pack(fill="x", padx=15, pady=(5, 8))

major_label = tk.Label(
    major_frame,
    text="Major / Degree",
    font=("Montserrat", 10, "bold"),
    bg="#f9d8e7",
    fg="#a64d79",
    width=18,
    anchor="w"
)
major_label.pack(side="left")

major_entry = tk.Entry(
    major_frame,
    width=28,
    font=("Montserrat", 10),
    bg="#fff7fb",
    fg="#5c4b51",
    insertbackground="#5c4b51"
)
major_entry.pack(side="left", padx=(10, 0))

skills_frame = tk.Frame(right_frame, bg="#f9d8e7")
skills_frame.pack(fill="x", padx=15, pady=(5, 8))

skills_label = tk.Label(
    skills_frame,
    text="Skills",
    font=("Montserrat", 10, "bold"),
    bg="#f9d8e7",
    fg="#a64d79",
    width=18,
    anchor="w"
)
skills_label.pack(side="left")

skills_entry = tk.Entry(
    skills_frame,
    width=28,
    font=("Montserrat", 10),
    bg="#fff7fb",
    fg="#5c4b51",
    insertbackground="#5c4b51"
)
skills_entry.pack(side="left", padx=(10, 0))

experience_frame = tk.Frame(right_frame, bg="#f9d8e7")
experience_frame.pack(fill="x", padx=15, pady=(5, 8))

experience_label = tk.Label(
    experience_frame,
    text="Experience",
    font=("Montserrat", 10, "bold"),
    bg="#f9d8e7",
    fg="#a64d79",
    width=18,
    anchor="nw"
)
experience_label.pack(side="left", pady=(2, 0))

experience_text = tk.Text(
    experience_frame,
    width=28,
    height=5,
    wrap="word",
    font=("Montserrat", 10),
    bg="#fff7fb",
    fg="#5c4b51",
    insertbackground="#5c4b51"
)
experience_text.pack(side="left", padx=(10, 0))

strengths_frame = tk.Frame(right_frame, bg="#f9d8e7")
strengths_frame.pack(fill="x", padx=15, pady=(5, 8))

strengths_label = tk.Label(
    strengths_frame,
    text="Personal Strengths",
    font=("Montserrat", 10, "bold"),
    bg="#f9d8e7",
    fg="#a64d79",
    width=18,
    anchor="nw"
)
strengths_label.pack(side="left", pady=(2, 0))

strengths_text = tk.Text(
    strengths_frame,
    width=28,
    height=5,
    wrap="word",
    font=("Montserrat", 10),
    bg="#fff7fb",
    fg="#5c4b51",
    insertbackground="#5c4b51"
)
strengths_text.pack(side="left", padx=(10, 0))


def analyze_job():
    job_description = job_text.get("1.0", tk.END).strip()
    name = name_entry.get().strip()
    major = major_entry.get().strip()
    skills = skills_entry.get().strip()
    experience = experience_text.get("1.0", tk.END).strip()
    strengths = strengths_text.get("1.0", tk.END).strip()

    if not job_description:
        messagebox.showwarning("Missing Job Description", "Please paste a job description before analyzing.")
        return

    skill_list = [skill.strip() for skill in skills.split(",") if skill.strip()]
    job_lower = job_description.lower()

    qualification_headers = [
        "qualifications",
        "requirements",
        "preferred qualifications",
        "basic qualifications",
        "what you'll need",
        "what you will need"
    ]

    analysis_text = job_lower
    for header in qualification_headers:
        if header in job_lower:
            analysis_text = job_lower[job_lower.index(header):]
            break

    common_job_skills = [
        "excel", "python", "sql", "communication", "teamwork",
        "leadership", "organization", "analytics", "data analysis",
        "reporting", "customer service", "project management",
        "research", "presentation", "problem solving", "detail oriented",
        "time management", "microsoft office", "powerpoint", "word"
    ]

    required_skills = []
    for keyword in common_job_skills:
        if keyword in analysis_text:
            required_skills.append(keyword)

    matched_skills = []
    missing_skills = []

    user_skills_lower = [skill.lower() for skill in skill_list]
    for required_skill in required_skills:
        if required_skill in user_skills_lower:
            matched_skills.append(required_skill)
        else:
            missing_skills.append(required_skill)

    if len(required_skills) == 0:
        match_level = "No clear required skills found"
    else:
        match_ratio = len(matched_skills) / len(required_skills)

        if match_ratio >= 0.7:
            match_level = "Strong Match"
        elif match_ratio >= 0.4:
            match_level = "Moderate Match"
        else:
            match_level = "Low Match"

    results_text.delete("1.0", tk.END)

    results_text.insert(tk.END, "==============================\n")
    results_text.insert(tk.END, "JOB DESCRIPTION\n")
    results_text.insert(tk.END, "==============================\n")
    results_text.insert(tk.END, job_description + "\n\n")

    results_text.insert(tk.END, "==============================\n")
    results_text.insert(tk.END, "PROFILE SUMMARY\n")
    results_text.insert(tk.END, "==============================\n")
    results_text.insert(tk.END, f"Name: {name}\n")
    results_text.insert(tk.END, f"Major / Degree: {major}\n")
    results_text.insert(tk.END, f"Skills: {skills}\n")
    results_text.insert(tk.END, f"Experience: {experience}\n")
    results_text.insert(tk.END, f"Personal Strengths: {strengths}\n\n")

    results_text.insert(tk.END, "==============================\n")
    results_text.insert(tk.END, "SKILL MATCH RESULTS\n")
    results_text.insert(tk.END, "==============================\n")
    results_text.insert(tk.END, f"Job Skills Found: {', '.join(required_skills) if required_skills else 'None found'}\n")
    results_text.insert(tk.END, f"Match Level: {match_level}\n")
    results_text.insert(tk.END, f"Matched Skills: {', '.join(matched_skills) if matched_skills else 'None'}\n")
    results_text.insert(tk.END, f"Missing Skills: {', '.join(missing_skills) if missing_skills else 'None'}\n")

    results_text.insert(tk.END, "\n==============================\n")
    results_text.insert(tk.END, "APPLICATION ADVICE\n")
    results_text.insert(tk.END, "==============================\n")

    if match_level == "Strong Match":
        results_text.insert(
            tk.END,
            "You appear to match many of the main skills in this posting. In your application, focus on your strongest relevant qualifications and use specific examples from your experience.\n"
        )
    elif match_level == "Moderate Match":
        results_text.insert(
            tk.END,
            "You match some important skills, but not all of them. In your application, emphasize the qualifications you do have and honestly connect your experience to the missing areas.\n"
        )
        if strengths:
            results_text.insert(
                tk.END,
                f"You could also highlight personal strengths such as: {strengths}.\n"
            )
    elif match_level == "Low Match":
        results_text.insert(
            tk.END,
            "You currently match only a small portion of the skills found in this posting. If you still want to apply, focus on transferable skills, willingness to learn, and relevant experience that shows potential.\n"
        )
        if strengths:
            results_text.insert(
                tk.END,
                f"Your personal strengths may still help your positioning, especially if you can support them with examples: {strengths}.\n"
            )
    else:
        results_text.insert(
            tk.END,
            "The app could not clearly determine the main required skills from this posting. Read the qualifications section carefully and focus your application on the most repeated requirements.\n"
        )


def clear_all_fields():
    job_text.delete("1.0", tk.END)
    name_entry.delete(0, tk.END)
    major_entry.delete(0, tk.END)
    skills_entry.delete(0, tk.END)
    experience_text.delete("1.0", tk.END)
    strengths_text.delete("1.0", tk.END)
    results_text.delete("1.0", tk.END)


button_frame = tk.Frame(root, bg="#fde6f2")
button_frame.pack(pady=(0, 15))

analyze_button = tk.Button(
    button_frame,
    text="Analyze Job",
    font=("Montserrat", 10, "bold"),
    bg="#e75480",
    fg="white",
    activebackground="#d94672",
    activeforeground="white",
    relief="flat",
    padx=18,
    pady=8,
    command=analyze_job
)
analyze_button.pack(side="left", padx=8)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Montserrat", 10, "bold"),
    bg="#f3b6cc",
    fg="#7a3e5a",
    activebackground="#eaa6bf",
    activeforeground="#7a3e5a",
    relief="flat",
    padx=18,
    pady=8,
    command=clear_all_fields
)
clear_button.pack(side="left", padx=8)

results_frame = tk.Frame(root, bg="#f9d8e7", bd=2, relief="ridge")
results_frame.pack(fill="both", expand=True, padx=30, pady=(0, 20))

results_label = tk.Label(
    results_frame,
    text="Analysis Results",
    font=("Montserrat", 16, "bold"),
    bg="#f9d8e7",
    fg="#e75480"
)
results_label.pack(pady=12)

results_text = tk.Text(
    results_frame,
    width=100,
    height=12,
    wrap="word",
    font=("Montserrat", 10),
    bg="#fff7fb",
    fg="#5c4b51",
    insertbackground="#5c4b51"
)
results_text.pack(padx=15, pady=(0, 12))

root.mainloop()