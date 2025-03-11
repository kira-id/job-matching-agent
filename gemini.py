import uuid
from google.genai.types import (
    Content,
    CreateCachedContentConfig,
    GenerateContentConfig,
    Part,
)
from google import genai

import numpy as np
from numpy import dot
from numpy.linalg import norm

model = 'models/gemini-1.5-flash-002'

client = genai.Client(
    api_key="REDACTED_SECRET_0")


GENERAL_TEMPLATE = """
Given:
{description}
===
Give me the {request} of it. give short response
""".strip()

MATCHING_TEMPLATE = """
Given a need and characteristic from A (company) and B (candidate):

**A (company)**:
{company}

**B (candidate)**:
{candidate}
===
Does the characteristic of A (candidate) match the need of B (company)? Explain and then last line answer with only probability of match from 1 to 100, only give number.
""".strip()

class RecruiterAI:
    def __init__(self, resume, cache_ttl="60s"):
        self.cache = client.caches.create(
            model=model,
            config=CreateCachedContentConfig(
                display_name='resume-01' + str(uuid.uuid4()), # used to identify the cache
                system_instruction="You extract and organize recruitment-related information from the provided context to aid in the hiring process. Your responses will focus on clarity and actionable insights for recruiters. Give as short response as possible.",
                contents=[Content(
                            role="user",
                            parts=[
                                Part.from_text(text=resume)
                                # Part.from_uri(
                                #     file_uri="gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
                                #     mime_type="application/pdf",
                                # ),
                                # Part.from_uri(
                                #     file_uri="gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
                                #     mime_type="application/pdf",
                                # ),
                            ],
                        )],
                ttl=cache_ttl,
            )
        )

    def get_information(self, requested_info):
        response = client.models.generate_content(
            model=model, contents=f"Give me the {requested_info} of it",
            config=GenerateContentConfig(
                cached_content=self.cache.name, temperature=0.0
            ),
        )
        
        print(requested_info, response.text)
        
        return response.text

    def get_information_embedding(
        self, requested_info):
        text = self.get_information(requested_info)
        
        return get_embedding(text)

from google.genai.types import EmbedContentConfig

def get_embedding(text):
    result = client.models.embed_content(
        model="text-embedding-004",
        contents=[text],
        config=EmbedContentConfig(
            task_type="SEMANTIC_SIMILARITY",  # Optional
            output_dimensionality=768,  # Optional
        ),
    )
    
    return np.array(result.embeddings[0].values)

def calculate_similarity(embedding_one, embedding_two):
    return dot(embedding_one, embedding_two) / (norm(embedding_one) * norm(embedding_two))

def match(employee, company):
    response = client.models.generate_content(
        model=model, contents=MATCHING_TEMPLATE.format(
            candidate=employee,
            company=company
        ),
        config=GenerateContentConfig(temperature=0.0),
    )
    print(response.text.lower())
    return float(response.text.splitlines()[-1]) / 100.
