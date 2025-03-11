from gemini import RecruiterAI, calculate_similarity, match, get_embedding

RESUME = """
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

COMPANY_PROFILE = """
Lokasi: Remote

Durasi: 6 bulan

Tipe: Magang/Intern



Deskripsi Pekerjaan

Kami mencari talenta muda yang memiliki keahlian dalam pengembangan backend menggunakan Python untuk bergabung sebagai Python Developer Intern. Kami tidak fokus pada latar belakang pendidikan—baik mahasiswa maupun lulusan SMK dipersilakan. Yang paling penting bagi kami adalah skill, semangat belajar, dan kemampuan bekerja dalam tim.



Sebagai Python Developer Intern, kamu akan bekerja dalam tim untuk mengembangkan backend aplikasi berbasis FastAPI, serta belajar mengintegrasikan berbagai layanan seperti database dan autentikasi.



Mengenai Kami

Koesnadi Konsultan AI adalah perusahaan dengan pengalaman lebih dari 6 tahun di industri IT dan lebih dari 4 tahun di bidang AI. Kami berspesialisasi dalam pengembangan Large Language Model (LLM) seperti ChatGPT serta membangun aplikasi end-to-end yang inovatif. Dengan pendekatan berbasis solusi nyata, kami membantu bisnis-bisnis menjadi lebih matang dalam penerapan AI yang benar-benar applicable. Tim kami berpengalaman dalam menangani proyek-proyek nyata dengan dampak yang signifikan. Kunjungi kami di www.koesnadi.com untuk informasi lebih lanjut.



Tanggung Jawab

Mengembangkan dan mengoptimalkan backend aplikasi menggunakan FastAPI.

Mengintegrasikan aplikasi dengan Firebase Firestore untuk penyimpanan data.

Menerapkan autentikasi dan otorisasi API.

Bekerja sama dengan tim frontend untuk memastikan integrasi yang lancar.

Mengikuti code review dan menerapkan best practices dalam pengembangan backend.

Aktif belajar dan meningkatkan skill di dunia backend development.



Kualifikasi

Memiliki pengalaman menggunakan Python dan FastAPI (dibuktikan dengan proyek yang pernah dikerjakan).

Menguasai konsep dasar REST API dan pengelolaan database.

Mampu mengintegrasikan sistem autentikasi dalam aplikasi backend.

Bisa bekerja dalam tim dan memiliki komunikasi yang baik.

Punya semangat belajar yang tinggi dan tidak takut menghadapi tantangan.



Persyaratan Tambahan

Coding Challenge: Kandidat harus menyelesaikan tantangan berikut:



Coding Challenge: FastAPI Task

Sebagai bagian dari proses seleksi, kami ingin melihat bagaimana kamu bekerja dengan FastAPI dan Firebase Firestore. Berikut adalah tantangan coding yang harus kamu selesaikan:



Tugas:

Buat sebuah REST API sederhana menggunakan FastAPI dengan fitur berikut:



CRUD API dengan Firebase FirestoreBuat API yang memungkinkan pengguna menambahkan, mengedit, membaca, dan menghapus data pribadi mereka sendiri.

Gunakan Firebase Firestore sebagai database.

Validasi dan DokumentasiGunakan Pydantic untuk validasi data.

Pastikan API memiliki dokumentasi otomatis dengan Swagger UI (bawaan FastAPI).



Pengumpulan:

Upload kode proyek ke GitHub atau platform repository lainnya.

Kirimkan link repository dan penjelasan singkat tentang bagaimana API bekerja.

Sertakan link demo video (opsional, tetapi nilai tambah jika ada).



Kami akan menilai berdasarkan fungsionalitas, kebersihan kode, dan pemahaman konsep dasar.



Siap menerima tantangan ini? Kirimkan lamaranmu beserta hasil coding challenge ke samuel@koesnadi.com. Hanya yang mengirimkan hasil coding challenge yang akan kami terima. Terima kasih, dan sampai jumpa!
"""

# COMPANY_PROFILE = """
# Lokasi: Remote

# Durasi: 6 bulan

# Tipe: Magang/Intern



# Deskripsi Pekerjaan

# Kami mencari talenta muda yang memiliki keahlian dalam Flutter untuk
# bergabung sebagai Flutter Developer Intern. Kami tidak fokus pada latar
# belakang pendidikan—baik mahasiswa maupun lulusan SMK dipersilakan.
# Yang paling penting bagi kami adalah skill, semangat belajar, dan kemampuan
# bekerja dalam tim.

# Sebagai Flutter Developer Intern, kamu akan bekerja dalam tim untuk
# mengembangkan aplikasi berbasis Flutter, serta belajar mengintegrasikan
# berbagai layanan backend, termasuk Firebase.



# Mengenai Kami

# Koesnadi Konsultan AI adalah perusahaan dengan pengalaman lebih dari 6
# tahun di industri IT dan lebih dari 4 tahun di bidang AI. Kami berspesialisasi
# dalam pengembangan Large Language Model (LLM) seperti ChatGPT serta
# membangun aplikasi end-to-end yang inovatif. Dengan pendekatan berbasis
# solusi nyata, kami membantu bisnis-bisnis menjadi lebih matang dalam
# penerapan AI yang benar-benar applicable. Tim kami berpengalaman dalam
# menangani proyek-proyek nyata dengan dampak yang signifikan. Kunjungi
# kami di www.koesnadi.com untuk informasi lebih lanjut.



# Tanggung Jawab

# Mengembangkan dan mengoptimalkan aplikasi menggunakan Flutter.
# Mengintegrasikan aplikasi dengan Firebase (Auth, Firestore, Storage, dll.).
# Berkolaborasi dengan tim dalam mengembangkan fitur-fitur baru.
# Mengikuti code review dan menerapkan best practices dalam
# pengembangan aplikasi.
# Aktif belajar dan meningkatkan skill di dunia mobile development.


# Kualifikasi
# Memiliki pengalaman menggunakan Flutter (dibuktikan dengan proyek
# yang pernah dikerjakan).
# Menguasai konsep dasar Dart dan Flutter framework.
# Mampu mengintegrasikan Firebase dalam aplikasi Flutter.
# Bisa bekerja dalam tim dan memiliki komunikasi yang baik.
# Punya semangat belajar yang tinggi dan tidak takut menghadapi
# tantangan.


# Persyaratan Tambahan

# Coding Challenge: Kandidat harus menyelesaikan tantangan berikut (lihat di
# bawah).



# Coding Challenge:

# Flutter Task

# Sebagai bagian dari proses seleksi, kami ingin melihat bagaimana kamu
# bekerja dengan Flutter dan Firebase. Berikut adalah tantangan coding yang
# harus kamu selesaikan:



# Tugas:

# Buat sebuah aplikasi Flutter sederhana dengan fitur berikut:

# Autentikasi Firebase: Gunakan Firebase Authentication untuk login dan
# register dengan email & password.
# Firestore Database: Buat fitur CRUD sederhana menggunakan Cloud
# Firestore.
# Setiap pengguna bisa menambahkan, mengedit, dan menghapus data
# pribadinya.
# UI Sederhana dan Responsif: Buat UI yang bersih dan responsif (tidak
# perlu desain kompleks, tetapi harus user-friendly).


# Pengumpulan:
# Upload kode proyek ke GitHub atau platform repository lainnya.
# Kirimkan link repository dan penjelasan singkat tentang bagaimana
# aplikasi bekerja.
# Sertakan link demo video (opsional, tetapi nilai tambah jika ada).


# Kami akan menilai berdasarkan fungsionalitas, kebersihan kode, dan
# pemahaman konsep dasar.

# Siap menerima tantangan ini? Kirimkan lamaranmu beserta hasil coding
# challenge ke samuel@koesnadi.com. Hanya yang mengirimkan hasil coding
# challenge yang akan kami terima. Terima kasih, dan sampai jumpa!
# """

# COMPANY_PROFILE = """
# About the job
# Job Description

# 1. Provide expert guidance to enterprise clients in designing scalable, reliable, and secure cloud solutions in adherence to best practices.

# 2. Drive the adoption of Alibaba Cloud services across various industries, demonstrating tangible business benefits.

# 3. Lead technical discussions with clients/partners and represent Alibaba Cloud at various events.

# 4. Create and disseminate technical resources such as blog posts, sample code, and demonstrations to empower customers to overcome technical challenges and accelerate their time-to-market.

# 5. Engage with the professional community through participation in industry events, including hackathons and user group meetings.



# Position Requirement

# 1. Bachelor’s Degree in Computer Science, Management Information Systems, Engineering, or a related technical field.

# 2. At least 5 years of total years of experience with hands-on experience with cloud platforms such as Alibaba Cloud, AWS, Google Cloud, or Azure, and experiences in designing and implementing complex IT solutions, including expertise in cloud-based environments and microservices architecture. 

# 3. Have a strong customer-facing skills with proven experience in roles such as consultant, solutions engineer, or solution architect. 

# 4. Proficiency in the principles of DevOps, including familiarity with common tools and practices. 

# 5. Understanding in Big Data, traditional AI/ML & Deep Learning, GenAI/LLM is an added value to the candidate. 

# 6. Understanding and experience about/with Internet or Digital Native Industry e.g On Demand Services, Health Tech, Agro Tech, etc is also an added value to the candidate. 

# 7. Alibaba Cloud Certification Professional (ACP) or Alibaba Cloud Certification Associate (ACA) certifications are preferred. 

# 8. Exceptional communication and presentation skills in Bahasa and English is a must.
# """
import re
import spacy
import pytextrank


    
# load a spaCy model, depending on language, scale, etc.
nlp = spacy.load("en_core_web_sm")

# add PyTextRank to the spaCy pipeline
nlp.add_pipe("textrank")

def clean_keyword(keyword):
    """Remove unnecessary symbols from keywords while preserving meaningful words."""
    return re.sub(r"[^\w\s-]", " ", keyword).strip()

def get_keywords(text):

    doc = nlp(text)

    # Process and clean keywords
    keywords = [clean_keyword(phrase.text) for phrase in doc._.phrases[:5]]
    
    # Remove empty strings that may result from cleaning
    keywords = [kw for kw in keywords if kw]

    return ", ".join(keywords)

# import google.generativeai as genai

# for m in genai.list_models():
#   if 'embedContent' in m.supported_generation_methods:
#     print(m.name)

print(get_keywords(RESUME))
print("---")
print(get_keywords(COMPANY_PROFILE))

print(
    calculate_similarity(
        get_embedding(get_keywords(RESUME)),
        get_embedding(get_keywords(COMPANY_PROFILE))))

exit()

FACTORS_TO_CONSIDER = [
    ("company interest", "profile interest", 10),
    ("skill requirement", "profile skill", 20),
    ("years of experience required", "years of experience", 7),
    ("minimum education degree required", "education degree", 7),
    # ("project/tasks to be done when accepted", "project/tasks that have been done", 10),
    # ("keywords", "keywords", 5)
]

recruiter_ai_candidate = RecruiterAI(RESUME)

recruiter_ai_company = RecruiterAI(COMPANY_PROFILE)

factor_sum = 0.0
factor_total = 0.0
for factor in FACTORS_TO_CONSIDER:
    embedding_company = recruiter_ai_company.get_information(factor[0])
    embedding_candidate = recruiter_ai_candidate.get_information(factor[1])

    factor_total += float(match(f"{factor[1]} is {embedding_candidate}", f"{factor[0]} is {embedding_company}")) * factor[2]

    # factor_total += calculate_similarity(embedding_company, embedding_candidate) * factor[2]
    # print(calculate_similarity(embedding_company, embedding_candidate))
    factor_sum += factor[2]
    
print(factor_total / factor_sum)

# result = client.models.embed_content(
#         model="text-embedding-004",
#         contents="What is the meaning of life?")


# embedding = np.array(result.embeddings[0].values)

# cos_sim = dot(embedding, embedding) / (norm(embedding) * norm(embedding))
# print(cos_sim)

# company interest and profile interest
# company requirement and profile skill
# years of experience required and years of experience given
# education degree
# the project to do and the project that has been done
# get keywords and keywords
