from openai import OpenAI
from dotenv import load_dotenv
from os import getenv as env
import asyncio
import httpx
import time
from promt import prmnt
load_dotenv()


async def openai_client():
    ai_api_key = env('OPEN_AI_KEY')
    return OpenAI(api_key=ai_api_key,
                  http_client = httpx.Client(
                        proxy = env('PROXY')
                  ))


async def get_name(text: str) -> str:
    client = await openai_client()
    if not text.strip():
        return ""
    time.sleep(1.5)
    completion = client.chat.completions.create(
        model="gpt-4o",
        temperature=0,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        messages=[
            {
                "role": "user",
                "content": f"Give me only the name of the project/property that this text says:\n{text}"
            }
        ]
    )
    return completion.choices[0].message.content

async def type_definition(text: dict[str, str]):
    client = await openai_client()

    time.sleep(1.5)
    completion = client.chat.completions.create(
        model="gpt-4o",
        temperature=1,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        messages=[
            {
                "role": "user",
                "content": f"{prmnt}:\n{text}"
            }
        ]
    )
    response_text = completion.choices[0].message.content.strip()
    return response_text


if __name__ == '__main__':
    print(asyncio.run(type_definition({"desc":"Mayıs ayı ortasında başlayan İnşaat yasakları 15 haziran itibariyle sona erdi. Yasaklar sırasında kurallara uymadığı tespit edilen inşaat şirketlerine 10 milyon 838 Bin lira ceza uygulandı. Mayıs ayı ortasında başlayan İnşaat yasakları 15 haziran itibariyle sona erdi. Yasaklar sırasında kurallara uymadığı tespit edilen inşaat şirketlerine 10 milyon 838 Bin lira ceza uygulandı. Turizm bölgelerinde 15 [&#8230;] İnşaat Yasakları Sona Erdi yazısı ilk önce Yapıgündem.com | İnşaat Sektörünün Haber Portalı üzerinde ortaya çıktı."})))

