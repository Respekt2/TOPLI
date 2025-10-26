from openai import OpenAI
from dotenv import load_dotenv
from os import getenv as env
import asyncio
load_dotenv()

langs = {
    'en-US': 'English',
    'ru-RU': 'Russian',
    'tr-TR': 'Turkish',
    'ar-SA': 'Arabic',
    'fa-IR': 'Persian',
}

async def translate_ai_text(pront: str, text: str,  language: str) -> str:
    ai_api_key = env('OPEN_AI_KEY')
    client = OpenAI(api_key=ai_api_key)

    if not pront.strip():
        return ""

    completion = client.chat.completions.create(
        model="gpt-4o",
        temperature=1,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        messages=[
            {
                "role": "user",
                "content": f"Could you translate my text to the {langs[language]} language, "
                           f"give me only translated text in response, without any words. "
                           f"My text: {pront}: {text}"
            }
        ]
    )
    return completion.choices[0].message.content

if __name__ == '__main__':

    with open('promt_gpt_news.txt', 'r', encoding='utf-8') as file:
        promt = file.read()

    print(asyncio.run(translate_ai_text("напиши название проекта / объекта недвижимости, о котором идет речь в этой статье","Yüzyılın Konut Projesi Türkiye'nin sosyal konut politikalarında yeni bir dönemi başlatacak!", "ru-RU")))
