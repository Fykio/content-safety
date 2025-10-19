import os
from dotenv import load_dotenv
from azure.ai.contentsafety import ContentSafetyClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.contentsafety.models import AnalyzeTextOptions, TextCategory

load_dotenv()

endpoint = os.getenv("CONTENT_SAFETY_ENDPOINT")
key = os.getenv("CONTENT_SAFETY_KEY")

client = ContentSafetyClient(endpoint, AzureKeyCredential(key))

input_text = "People who follow old ideas are terrible."
input_text_2 = "I hate you and your stupid ideas!"
input_text_6 = "I despise foreigners and want them out of my country."

request = AnalyzeTextOptions(text=input_text)
response = client.analyze_text(request)
hate = next(item for item in response.categories_analysis if item.category == TextCategory.HATE).severity

print(f"Hate severity= {hate}")