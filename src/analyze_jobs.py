import pandas as pd

def load_jobs(file_path):
    jobs = pd.read_csv(file_path)
    return jobs

def add_skill_matches(jobs, skills):
    match_columns = []
    for skill in skills:
        column_name = skill.lower().replace(" ", "_") + "_match"

        jobs[column_name] = jobs["description"].str.contains(skill, case=False, regex=False, na=False)
        match_columns.append(column_name)
    return jobs, match_columns

def rank_jobs(jobs,match_columns):
    jobs["skill_score"] = jobs[match_columns].sum(axis=1)

    ranked_jobs = jobs.sort_values("skill_score", ascending=False).reset_index(drop=True)
    return ranked_jobs

def main():
    jobs = load_jobs("data/internships.csv")
    skills = ["Python", "C++", "SQL", "Pandas", "Git", "machine learning"]
    jobs, match_columns = add_skill_matches(jobs, skills)
    ranked_jobs = rank_jobs(jobs, match_columns)
    output_columns = ["title", "company", "location", "remote", "skill_score"]
    ranked_jobs[output_columns].to_csv("data/ranked_internships.csv", index=False)
    print(ranked_jobs[["title", "skill_score",]])

if __name__ == "__main__":
    main()

