import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

random.seed(42)
np.random.seed(42)

# ── Users (100 rows from the Google Sheet + extra to 200) ──────────────────
users_raw = [
    ("U00001","wilsonjordan",15,"Male"),("U00002","angela22",29,"Female"),
    ("U00003","morrisonamanda",33,"Female"),("U00004","fthornton",23,"Female"),
    ("U00005","fostergeoffrey",21,"Male"),("U00006","jacksonjose",21,"Male"),
    ("U00007","grodriguez",24,"Male"),("U00008","adkinsapril",33,"Female"),
    ("U00009","heathercallahan",20,"Female"),("U00010","qlam",34,"Female"),
    ("U00011","ashley16",15,"Female"),("U00012","mirandatimothy",15,"Female"),
    ("U00013","cherrykathleen",33,"Female"),("U00014","huertatimothy",30,"Male"),
    ("U00015","tbaker",27,"Female"),("U00016","josephmullins",32,"Male"),
    ("U00017","theresa55",24,"Male"),("U00018","nicole97",24,"Female"),
    ("U00019","rlawson",24,"Female"),("U00020","evansmichael",27,"Female"),
    ("U00021","autumn63",15,"Male"),("U00022","patriciaadkins",31,"Male"),
    ("U00023","micheal78",32,"Male"),("U00024","steven43",18,"Female"),
    ("U00025","georgewhite",34,"Male"),("U00026","andrew02",19,"Male"),
    ("U00027","hunter32",31,"Male"),("U00028","zgomez",30,"Female"),
    ("U00029","hartmanjon",30,"Male"),("U00030","david76",34,"Male"),
    ("U00031","lovedavid",30,"Male"),("U00032","veronica83",18,"Male"),
    ("U00033","rodrigueznatalie",25,"Male"),("U00034","ilopez",32,"Female"),
    ("U00035","chernandez",32,"Male"),("U00036","coxmichael",24,"Female"),
    ("U00037","lisabraun",31,"Female"),("U00038","williamselizabeth",35,"Male"),
    ("U00039","blackdanielle",16,"Female"),("U00040","briannamurphy",15,"Male"),
    ("U00041","april65",19,"Female"),("U00042","christopher62",32,"Male"),
    ("U00043","tommy21",31,"Male"),("U00044","rileyapril",19,"Male"),
    ("U00045","rodneystevens",23,"Female"),("U00046","usimpson",29,"Female"),
    ("U00047","westbrian",34,"Male"),("U00048","willie71",19,"Male"),
    ("U00049","nclark",32,"Male"),("U00050","rewing",33,"Male"),
    ("U00051","crystal12",32,"Female"),("U00052","daniel48",25,"Female"),
    ("U00053","tara07",34,"Female"),("U00054","jessicaparker",22,"Female"),
    ("U00055","hallandrea",31,"Female"),("U00056","vcrawford",22,"Female"),
    ("U00057","thomasrobin",18,"Male"),("U00058","egomez",30,"Female"),
    ("U00059","elizabeth16",32,"Male"),("U00060","albert28",26,"Male"),
    ("U00061","vincent12",32,"Female"),("U00062","howenathaniel",28,"Female"),
    ("U00063","lisawong",34,"Female"),("U00064","donnabarker",33,"Female"),
    ("U00065","michaelcurtis",29,"Male"),("U00066","wwest",26,"Female"),
    ("U00067","jessica24",28,"Female"),("U00068","marshmichelle",32,"Male"),
    ("U00069","gainesandrew",27,"Female"),("U00070","mgonzales",25,"Female"),
    ("U00071","kevin94",30,"Female"),("U00072","hallanthony",17,"Female"),
    ("U00073","katie83",16,"Male"),("U00074","nunezapril",19,"Male"),
    ("U00075","hfarley",22,"Male"),("U00076","justinwatkins",34,"Male"),
    ("U00077","shannon49",20,"Male"),("U00078","ahouston",32,"Female"),
    ("U00079","aburke",28,"Male"),("U00080","mortonandrew",35,"Female"),
    ("U00081","smithdanny",18,"Female"),("U00082","susankidd",31,"Male"),
    ("U00083","james92",16,"Male"),("U00084","xperez",20,"Male"),
    ("U00085","scottluna",22,"Female"),("U00086","nicole62",27,"Female"),
    ("U00087","sjoseph",19,"Female"),("U00088","tgarcia",23,"Male"),
    ("U00089","austinspears",30,"Male"),("U00090","sethchavez",34,"Male"),
    ("U00091","joseph88",35,"Male"),("U00092","carl44",31,"Male"),
    ("U00093","sextonelizabeth",16,"Male"),("U00094","qtaylor",27,"Male"),
    ("U00095","ojohnson",20,"Male"),("U00096","wesley99",34,"Female"),
    ("U00097","donnawilliams",25,"Male"),("U00098","sarah43",31,"Male"),
    ("U00099","wharrison",29,"Female"),("U00100","user100",22,"Female"),
]

# Add 100 more synthetic users
names_m = ["alexjones","briansmith","carlosr","davidlee","ethanw","frankb","garym","henryt","ianc","jacobf"]
names_f = ["amywhite","bettyg","carolh","dianap","ellens","faithm","graceh","hannahj","irisk","juliam"]
for i in range(101, 201):
    uid = f"U{i:05d}"
    age = random.randint(15, 50)
    gender = random.choice(["Male","Female"])
    name = random.choice(names_m if gender=="Male" else names_f) + str(random.randint(1,99))
    users_raw.append((uid, name, age, gender))

users_df = pd.DataFrame(users_raw, columns=["UserID","UserName","Age","Gender"])

# ── Courses ────────────────────────────────────────────────────────────────
courses_data = [
    ("C001","Python for Beginners","Technology","Online","Beginner"),
    ("C002","Data Science Fundamentals","Technology","Online","Intermediate"),
    ("C003","Machine Learning A-Z","Technology","Online","Advanced"),
    ("C004","Web Development Bootcamp","Technology","Hybrid","Intermediate"),
    ("C005","Digital Marketing Basics","Business","Online","Beginner"),
    ("C006","Business Analytics","Business","Online","Intermediate"),
    ("C007","Entrepreneurship 101","Business","In-Person","Beginner"),
    ("C008","Financial Planning","Business","Online","Intermediate"),
    ("C009","Graphic Design Essentials","Design","Online","Beginner"),
    ("C010","UI/UX Design Mastery","Design","Online","Advanced"),
    ("C011","Adobe Illustrator","Design","Hybrid","Intermediate"),
    ("C012","Photography Basics","Arts","Online","Beginner"),
    ("C013","Creative Writing Workshop","Arts","In-Person","Beginner"),
    ("C014","Music Theory","Arts","Online","Intermediate"),
    ("C015","Public Speaking","Communication","In-Person","Beginner"),
    ("C016","Business Communication","Communication","Online","Intermediate"),
    ("C017","English for Professionals","Communication","Online","Beginner"),
    ("C018","Statistics for Data Analysis","Mathematics","Online","Intermediate"),
    ("C019","Calculus Refresher","Mathematics","Online","Beginner"),
    ("C020","Advanced Linear Algebra","Mathematics","Online","Advanced"),
    ("C021","Cybersecurity Basics","Technology","Online","Beginner"),
    ("C022","Cloud Computing AWS","Technology","Online","Advanced"),
    ("C023","Project Management","Business","Online","Intermediate"),
    ("C024","Leadership Skills","Business","In-Person","Intermediate"),
    ("C025","Interior Design","Design","Online","Beginner"),
]

courses_df = pd.DataFrame(courses_data, columns=["CourseID","CourseName","CourseCategory","CourseType","CourseLevel"])

# ── Transactions ───────────────────────────────────────────────────────────
# Age-biased course preferences
def pick_courses_for_user(age, gender):
    if age < 18:
        preferred = ["C001","C009","C012","C013","C015","C019"]
    elif age <= 25:
        preferred = ["C001","C002","C004","C005","C009","C015","C017","C021"]
    elif age <= 35:
        preferred = ["C002","C003","C006","C008","C010","C016","C018","C022","C023"]
    elif age <= 45:
        preferred = ["C006","C007","C008","C023","C024","C020","C016"]
    else:
        preferred = ["C007","C008","C015","C024","C019","C017"]

    if gender == "Female":
        preferred += ["C009","C010","C012","C013","C016"]
    else:
        preferred += ["C001","C003","C021","C022","C018"]

    all_ids = [c[0] for c in courses_data]
    weights = [3 if c in preferred else 1 for c in all_ids]
    n = random.randint(1, 5)
    chosen = random.choices(all_ids, weights=weights, k=n)
    return list(set(chosen))

transactions = []
tid = 1
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)

for _, user in users_df.iterrows():
    courses = pick_courses_for_user(user["Age"], user["Gender"])
    for cid in courses:
        date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
        transactions.append((f"T{tid:05d}", user["UserID"], cid, date.strftime("%Y-%m-%d")))
        tid += 1

transactions_df = pd.DataFrame(transactions, columns=["TransactionID","UserID","CourseID","TransactionDate"])

# Save
users_df.to_csv("/home/claude/edupro_project/users.csv", index=False)
courses_df.to_csv("/home/claude/edupro_project/courses.csv", index=False)
transactions_df.to_csv("/home/claude/edupro_project/transactions.csv", index=False)

print(f"Users: {len(users_df)}")
print(f"Courses: {len(courses_df)}")
print(f"Transactions: {len(transactions_df)}")
print("\nAge distribution:")
print(users_df["Age"].describe())
print("\nGender split:")
print(users_df["Gender"].value_counts())
