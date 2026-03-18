import pandas as pd
import os

def run_report():
    file_path = 'data/final/jobs.csv'
    if not os.path.exists(file_path):
        print("Dataset not found. Run Scrapy first!")
        return

    df = pd.read_csv(file_path)
    print("\n--- AIRBNB HIRING TRENDS REPORT ---")
    
    # --- THE FIX IS HERE ---
    # Convert 'required_skills' to string and fill empty (NaN) values with ""
    df['required_skills'] = df['required_skills'].astype(str).replace('nan', '')
    
    # 1. Skills count
    # We split the skills, then remove any empty strings from the list
    all_skills = df['required_skills'].str.split(', ').explode()
    all_skills = all_skills[all_skills != ""] # Remove the empty entries
    
    print("\n🔥 Top 5 Most Demanded Skills:")
    if not all_skills.empty:
        print(all_skills.value_counts().head(5))
    else:
        print("No specific skills identified in the dataset.")

    # 2. Entry level count
    entry = df[df['job_title'].str.contains('Intern|Junior|University|Entry', case=False, na=False)]
    print(f"\n👶 Entry-Level/Intern Roles Found: {len(entry)}")

    # 3. Location count
    print("\n📍 Top Locations:")
    print(df['location'].value_counts().head(3))

if __name__ == "__main__":
    run_report()