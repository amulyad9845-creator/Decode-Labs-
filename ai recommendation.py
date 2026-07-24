import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Dataset defined directly in memory
jobs = ["Data Scientist", "DevOps Engineer", "Backend Developer", "Cybersecurity Specialist", "Cloud Architect"]
skills = [
    "Python SQL ML Data Analysis Statistics Pandas",
    "AWS Docker Kubernetes CI/CD Automation Linux Python",
    "Java Python SQL APIs Django Node.js Databases",
    "Network Security Cryptography Python Linux Vulnerability Penetration",
    "AWS Cloud Architecture DevOps Security Networking Infrastructure"
]
df = pd.DataFrame({'Job_Role': jobs, 'Skills': skills})

# 2. Ingestion (Step 1)
print("=== DECODELABS TECH STACK RECOMMENDER ===")
u1 = input("Enter Skill 1: ").strip()
u2 = input("Enter Skill 2: ").strip()
u3 = input("Enter Skill 3: ").strip()
user_skills = f"{u1} {u2} {u3}"

# 3. Scoring (Step 2: TF-IDF & Cosine Similarity)
vec = TfidfVectorizer()
tfidf_matrix = vec.fit_transform(df['Skills'].tolist() + [user_skills])
scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1]).flatten()

# 4. Sorting & Top-3 Filtering (Steps 3 & 4)
df['Score'] = scores
top3 = df.sort_values(by='Score', ascending=False).head(3).copy()
top3['Match Score'] = top3['Score'].apply(lambda s: f"{s * 100:.1f}%")

print("\n-----------------------------------------")
print("          TOP-3 MATCHED ROLES            ")
print("-----------------------------------------")
print(top3[['Job_Role', 'Match Score']].to_string(index=False))
print("-----------------------------------------")