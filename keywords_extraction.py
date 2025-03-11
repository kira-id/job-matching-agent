text = """
EDUCATION
Gunadarma University 2020 - 2024
Faculty of Computer Science and Information Technology
Information Systems
GPA: 3.91/4.00
Thesis Implementation of CNN for Classification of Corneal Ulcers in Fluorescein Eye.
- Developed a Convolution Nerual Network (CNN)model to classify various types of corneal ulcers.
- Addressed the challenge of limited data by employing augmentation techniques.
- Identified the impact of data leakage during the data splitting process for CNN modeling.
Assesment Project of Competence in Data Analyst Badan Nasional Sertifikasi Profesi(BNSP)
- Processed datasets using Python programming language and Google Colab as the code editor.
- Performed data pre-processing tasks, including data cleaning, discretization, and feature engineering, to
prepare the data for visualization.
- Conducted data visualization using libraries such as Matplotlib, Seaborn, and Looker Studio.
- Successfully applied machine learning techniques for both supervised and unsupervised tasks on the
FordGoBike2019 dataset, including K-Means and DBSCAN clustering algorithms..
CERTIFICATION
- Certificate of Competence in the Area Data Analyst (BNSP) | 2024 – 2027
- Creating Business Intelligence (Gunadarma University) | 07/2024 – current
- Data Preparation for Business Processes (Gunadarma University) | 12/2023 – current
- Kickstart Data Science Journey (Dicoding Indonesia) | 04/2023 – current
SKILLS
- Microsoft Office (Intermediate)
- Python(Intermediate)
- Looker Studio (Intermediate)
- HTML &CSS(Intermediate)
- JavaScript(Intermediate)
- Machine Learning(Basic)
- Google Cloud Platform(Basic)
- MySQL(Basic)
- Data Science (Basic)
EXPERIENCE
Study Independent Feb 2023 – July 2023
at Bangkit Academy 2023 By Google, GoTo, Traveloka
Capstone Project :
-Built the Backend architecture for the CRM application successfully.
-Developed all REST APIs required for the product application effectively.
-Configured and deployed the Backend to Google Cloud Platform using App Engine successfully.
-Integrated the Backend with Firebase Firestore for proper database management.
Internhship Data Promt Engineer July 2023 – Aug 2023
at Altimeda Cipta Visitama
- Converts the document to text and makes the dataset Ai prompt.
- Create variations of the Ai prompt dataset for answers and prompts
LANGUAGE
• Bahasa Indonesia (Native) • Bahasa Inggris (Basic)
ISA TARMANA MUSTOPA
+6281220952593 | isatarmanamustopa54@gmail.com | github.com/TarmanaM
| linkedin.com/in/isatarmanamustopa | Pasar Minggu, Jakarta Selatan
Fresh Graduate of Information System at Gunadarma University. Enthusiastic in learning new things, want to apply the
knowledge that has been learned and want to contribute to the work in the field of Machine Learning. Have a strong
understanding, analysis and logic in programming languages. Can adapt well with the latest frameworks, libraries, and
supporting software. Have other skills and insights such as data analyst, system analyst, web programming, and graphic
design that can support collaboration.
"""

import spacy
import pytextrank

# load a spaCy model, depending on language, scale, etc.
nlp = spacy.load("en_core_web_sm")

# add PyTextRank to the spaCy pipeline
nlp.add_pipe("textrank")
doc = nlp(text)

# examine the top-ranked phrases in the document
for phrase in doc._.phrases[:10]:
    print(phrase.text)
