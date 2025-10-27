from openai import OpenAI
from dotenv import load_dotenv
from os import getenv as env
import asyncio
from schema import Topic
import httpx
import time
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
                "content": f"{promt}:\n{text}"
            }
        ]
    )
    response_text = completion.choices[0].message.content.strip()
    return Topic[response_text]


if __name__ == '__main__':
    print(asyncio.run(type_definition({'description': '“Ev Sahibi Türkiye” sloganıyla yürütülecek olan 500 bin yeni sosyal konut projesinde aylık taksitler 6 bin 750 TL’den başlıyor.', 'content': '&lt;p&gt;Cumhurbaşkanı Recep Tayyip Erdoğan, İstanbul Başakşehir Kayabaşı&amp;rsquo;nda d&amp;uuml;zenlenen &amp;ldquo;Y&amp;uuml;zyılın Konut Projesi 500 Bin Sosyal Konut Tanıtım T&amp;ouml;reni&amp;rdquo;nde projenin ayrıntılarını a&amp;ccedil;ıkladı.&amp;nbsp;&lt;/p&gt; &lt;p&gt;Konu ile ilgili olarak verilen bilgilere g&amp;ouml;re s&amp;ouml;z konusu t&amp;ouml;rene &amp;Ccedil;evre, Şehircilik ve İklim Değişikliği Bakanı Murat Kurum da katıldı ve 2022&amp;rsquo;de başlatılan İlk Evim Projesi kapsamında tamamlanan konutların hak sahiplerine anahtar teslimi yapıldı. Bakan Kurum projeye ilişkin detayları sosyal medya hesabından paylaştı.&lt;/p&gt; &lt;h2&gt;&lt;img src=&apos;/resim/tamboyut/NTgzNTQzMD-500-bin-yeni-sosyal-konut-projesinde-aylik-taksitler-6-bin-750-tlden-basliyor.jpg&apos;/&gt;&lt;/h2&gt; &lt;h2&gt;Y&amp;Uuml;ZDE 10 PEŞİNATLA&lt;/h2&gt; &lt;p&gt;&amp;ldquo;Ev Sahibi T&amp;uuml;rkiye&amp;rdquo; sloganıyla y&amp;uuml;r&amp;uuml;t&amp;uuml;lecek projeyle TOKİ aracılığıyla 81 ilde 500 bin sosyal konut inşa edilecek. Ama&amp;ccedil;, evi olmayan dar gelirli vatandaşların uygun koşullarla konut sahibi olmasını sağlamak ve y&amp;uuml;ksek konut/kira fiyatlarını dengelemek. Konutlar y&amp;uuml;zde 10 peşinat ve 240 aya varan vadeyle satılacak.&lt;/p&gt; &lt;p&gt;Proje kapsamında 55, 65 ve 80 metrekare b&amp;uuml;y&amp;uuml;kl&amp;uuml;ğ&amp;uuml;nde daireler yapılacak. İllere g&amp;ouml;re dağılımda İstanbul&amp;rsquo;da 100 bin, Ankara&amp;rsquo;da 30.780, İzmir&amp;rsquo;de 21.520, Gaziantep&amp;rsquo;te 13.940, Konya&amp;rsquo;da 13.670, Şanlıurfa&amp;rsquo;da 13.190 ve Diyarbakır&amp;rsquo;da 12.170 konut planlanıyor.&lt;/p&gt; &lt;p&gt;Kontenjanlar şu şekilde: şehit aileleri, ter&amp;ouml;r, harp ve vazife malulleri ile gazilere y&amp;uuml;zde 5; engellilere y&amp;uuml;zde 5; emeklilere y&amp;uuml;zde 20; &amp;uuml;&amp;ccedil; ve daha fazla &amp;ccedil;ocuklu ailelere y&amp;uuml;zde 10; gen&amp;ccedil;lere y&amp;uuml;zde 20. Kalan y&amp;uuml;zde 40 diğer başvuru sahiplerine ayrılacak.&lt;/p&gt; &lt;p&gt;Başvuru i&amp;ccedil;in 18 yaşını doldurmuş ve en az 10 yıldır T.C. vatandaşı olmak gerekiyor. Başvuranın eşi ve &amp;ccedil;ocukları dahil &amp;uuml;zerinde konut tapusu bulunmayacak. Hane halkı aylık net gelir sınırı İstanbul i&amp;ccedil;in en fazla 145 bin TL, diğer iller i&amp;ccedil;in en fazla 127 bin TL olarak belirlendi.&amp;nbsp;&lt;/p&gt; &lt;p&gt;Şehit aileleri ile ter&amp;ouml;r, harp ve vazife malulleri gelir şartından muaf olacak. Başvuru yapılacak yerleşimde en az 1 yıl ikamet şartı aranacak. Emekliler ve deprem b&amp;ouml;lgesi illerinde n&amp;uuml;fusa kayıt veya en az 1 yıl ikamet şartı ge&amp;ccedil;erli olacak.&lt;/p&gt; &lt;p&gt;&lt;img src=&apos;/resim/tamboyut/NDMxMTYyNj-500-bin-yeni-sosyal-konut-projesinde-aylik-taksitler-6-bin-750-tlden-basliyor.jpg&apos;/&gt;&lt;/p&gt; &lt;h2&gt;BAŞVURULAR 10 KASIM&amp;rsquo;DA BAŞLIYOR&lt;/h2&gt; &lt;p&gt;Başvurular 10 Kasım&amp;ndash;19 Aralık 2025 tarihleri arasında Ziraat Bankası, Halkbank ve Emlak Katılım şubeleri ile e-Devlet &amp;uuml;zerinden alınacak. Hak sahipliği kuraları 29 Aralık 2025&amp;ndash;27 Şubat 2026 arasında &amp;ccedil;ekilecek. Konut teslimleri Mart 2027&amp;rsquo;den itibaren başlayacak.&lt;/p&gt; &lt;p&gt;İstanbul&amp;rsquo;da 100 bin konuta ek olarak 15 bin kiralık sosyal konut &amp;uuml;retilecek. Bu konutlar &amp;uuml;&amp;ccedil; yıl s&amp;uuml;reyle kiraya verilecek ve kira bedelleri piyasa rayicinin altında belirlenecek. Y&amp;ouml;netim, bakım ve denetim kamu tarafından y&amp;uuml;r&amp;uuml;t&amp;uuml;lecek.&lt;/p&gt; &lt;h2&gt;AYLIK TAKSİTLER 6 BİN 750 TL&amp;rsquo;DEN BAŞLIYOR&lt;/h2&gt; &lt;p&gt;&lt;br /&gt; &lt;strong&gt;&amp;Ouml;deme planına g&amp;ouml;re,&lt;/strong&gt;&lt;/p&gt; &lt;p&gt;&lt;strong&gt;-İstanbul dışındaki illerde;&lt;/strong&gt;&lt;/p&gt; &lt;p&gt;-55 metrekare alana sahip 1+1 daireler 1.800.000 TL (y&amp;uuml;zde 10 peşinat 180.000 TL, 240 ay, aylık 6.750 TL),&lt;/p&gt; &lt;p&gt;-65 metrekare alana sahip &amp;nbsp;2+1 daireler 2.200.000 TL (peşinat 220.000 TL, aylık 8.250 TL), 80 metrekare alana sahip 2+1 daireler 2.650.000 TL (peşinat 265.000 TL, aylık 9.938 TL). İ&lt;/p&gt; &lt;p&gt;&lt;strong&gt;-İstanbul&amp;rsquo;da;&lt;/strong&gt;&lt;/p&gt; &lt;p&gt;-55 metrekare alana sahip 1+1 daireler 1.950.000 TL (peşinat 195.000 TL, aylık 7.313 TL),&lt;/p&gt; &lt;p&gt;-65 metrekare alana sahip 2+1 daireler 2.450.000 TL (peşinat 245.000 TL, aylık 9.188 TL),&lt;/p&gt; &lt;p&gt;-80 metrekare alana sahip &amp;nbsp;2+1 daireler 2.950.000 TL (peşinat 295.000 TL, aylık 11.063 TL) olarak a&amp;ccedil;ıklandı.&lt;/p&gt; &lt;p&gt;&lt;br /&gt; &amp;nbsp;&lt;/p&gt;'})))


