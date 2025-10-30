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

    with open('promt_gpt_news.txt', 'r', encoding='utf-8') as file:
        promt = file.read()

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
                "content": f"{prmnt}:\n{text}"
            }
        ]
    )
    response_text = completion.choices[0].message.content.strip()
    return response_text


if __name__ == '__main__':
    print(asyncio.run(type_definition({"desc":"Türkiye hazır beton ve inşaat sektörünün en prestijli buluşmalarından biri olan BETON 2025 Hazır Beton Fuarı ve Zirvesi , 12-15 Kasım 2025 tarihlerinde İstanbul Fuar Merkezi’nde kapılarını açacak. Zirvede, sektörün geleceğini şekillendiren en yeni teknolojiler, sürdürülebilirlik çözümleri ve inovasyon odaklı ürünler sergilenecek. Yapıchem Kimya da bu önemli zirvenin resmi sponsoru olarak yer alıyor. Yapı kimyasalları [&#8230;] Yapıchem Kimya BETON 2025 Hazır Beton Zirvesi Resmi Sponsoru Oldu yazısı ilk önce Yapıgündem.com | İnşaat Sektörünün Haber Portalı üzerinde ortaya çıktı. ",
                                       "title": "Yapıchem Kimya BETON 2025 Hazır Beton Zirvesi Resmi Sponsoru Oldu ",
                                       "cont":"Türkiye hazır beton ve inşaat sektörünün en prestijli buluşmalarından biri olan BETON 2025 Hazır Beton Fuarı ve Zirvesi , 12-15 Kasım 2025 tarihlerinde İstanbul Fuar Merkezi’nde kapılarını açacak. Zirvede, sektörün geleceğini şekillendiren en yeni teknolojiler, sürdürülebilirlik çözümleri ve inovasyon odaklı ürünler sergilenecek. Yapıchem Kimya da bu önemli zirvenin resmi sponsoru olarak yer alıyor. Yapı kimyasalları sektörünün öncülerinden Yapıchem Kimya, yapı dünyasının en prestijli buluşmalarından biri olan BETON 2025 Zirvesi’ne resmi sponsor olarak destek veriyor. 12-15 Kasım 2025 tarihlerinde İstanbul Fuar Merkezi’nde düzenlenecek etkinlik, sektör profesyonellerini, yenilikçi ürünleri ve sürdürülebilir teknolojileri bir araya getirecek. Fuar ile eş zamanlı düzenlenecek BETON 2025 Zirvesi, ekonomiden sürdürülebilirliğe, düşük karbon stratejilerinden dijitalleşmeye kadar geniş bir yelpazede oturumlara ev sahipliği yapacak. Zirvede Yapıchem Kimya yalnızca sponsor değil, aynı zamanda sektöre yön veren bir fikir lideri olarak da yerini alacak. Özel tasarlanmış standında çevre dostu ürünlerini, inovatif çözümlerini ve Ar-Ge çalışmalarını ziyaretçilerle buluşturacak. Sektör Profesyonelleri Bir Araya Geliyor BETON 2025 Hazır Beton Fuarı ve Zirvesi, 12 binden fazla ziyaretçiyi ve yüzlerce katılımcı firmayı bir araya getirecek. Hazır beton, çimento, agrega üreticileri ile inşaat firmaları, kamu kurumları, müteahhitler, tedarikçiler ve akademisyenler bu etkinlikte bir araya gelerek sektörün nabzını tutacak. &nbsp;“Bu Zirve Sektörün Geleceğini Şekillendiriyor” Yapıchem Kimya Genel Müdürü Pınar Arıcan Bayramiçli, zirveye ilişkin açıklamasında şunları söyledi: ““Yapıchem Kimya olarak, yalnızca ürünlerimizle değil, aynı zamanda sektörümüzün geleceğine katkı sağlayacak platformlarda yer almayı da önemsiyoruz. BETON 2025, yapı kimyasalları ve beton teknolojilerinde dünyadaki en güncel gelişmelerin takip edilebildiği, profesyonellerin buluştuğu önemli bir organizasyon. Resmi sponsor olarak bu değerli zirveye destek vermekten büyük mutluluk duyuyoruz. Burada yer almak, sektörün tüm paydaşlarıyla bilgi paylaşımını, iş birliğini ve yenilikçiliği teşvik eden önemli bir görev.” Etkinlik boyunca Yapıchem Kimya standı, ileri teknoloji çözümleri, çevre dostu ürünleri ve sürdürülebilir üretim anlayışıyla, ziyaretçilere yalnızca bugünü değil, yarının yapı dünyasını da deneyimleme fırsatı sunacak. Yapıchem Kimya Hakkında: 2011 yılında kurulan Yapıchem Kimya Sanayi A.Ş. Türkiye’deki geniş üretim ağı, inovasyon ve teknoloji odaklı vizyonu ve her yıl genişleyen uluslararası bayi ağı ile küresel pazarda Beton, Çimento ve İnşaat sektörlerine yüksek kaliteli özel kimyasallar üretmektedir. %100 Türk sermayesi ile kurulmuş olan Yapıchem Kimya; Türkiye sınırları içinde stratejik noktalarda faaliyet gösteren, yıllık toplam üç yüz bin tonluk üretim kapasitesine sahip üretim sahaları, en gelişmiş teknolojik imkânlar ile donatılmış Beton, Çimento ve Ar-Ge laboratuvarları ve konusunda uzman geniş teknik kadrosu ile müşterilerinin özel ihtiyaçlarına yönelik yenilikçi ve performansı yüksek çözümler üretmektedir.&nbsp; Yapıchem Kimya BETON 2025 Hazır Beton Zirvesi Resmi Sponsoru Oldu yazısı ilk önce Yapıgündem.com | İnşaat Sektörünün Haber Portalı üzerinde ortaya çıktı."})))

