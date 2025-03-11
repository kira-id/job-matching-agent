from transformers import pipeline
sentiment_pipeline = pipeline("sentiment-analysis")
data = [
    "candidate b's profile shows an interest in mobile development (android), which is related to flutter development, but not a direct match.  the company, a, specifically requires flutter experience with firebase integration and crud operations, demonstrated through a coding challenge.  while b's interest in mobile development suggests some potential, there's no explicit mention of flutter experience, firebase, or crud operations.  the strong interest in llms is irrelevant to the internship's requirements.  therefore, the match is partial and contingent on b possessing the necessary flutter skills.",
    "the company a is open to candidates with internship experience, and the candidate b possesses multiple internships and projects.  while b lacks extensive full-time experience, the company's stated requirement focuses on internships, making b a potentially strong candidate. the lack of full-time experience is not a disqualifying factor based on a's stated needs.",
    "it is alright. not good but also not bad"
]
print(sentiment_pipeline(data))
