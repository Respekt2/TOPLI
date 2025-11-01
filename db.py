from tortoise import Tortoise
from tortoise import models, fields
from dateutil import parser
import asyncio
from parser import infoRealEstate
from dotenv import load_dotenv
from os import getenv as env
from ai import get_name, type_definition
load_dotenv()

class News(models.Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=255)
    desc = fields.TextField()
    cont = fields.TextField(null=True)
    ts = fields.DatetimeField(auto_now_add=True)
    project = fields.ForeignKeyField('models.Project', related_name='news')
    topic = fields.IntField()

    class Meta:
        table = "news"

class Project(models.Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255)
    developer = fields.ForeignKeyField('models.Developer', related_name='projects')

    class Meta:
        table = "project"

class Developer(models.Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255)

    class Meta:
        table = "developer"


async def init_db():
    await Tortoise.init(
        db_url=f'postgres://{env('POSTGRES_USER')}:{env('POSTGRES_PASSWORD')}@localhost:{env('POSTGRES_PORT')}/{env('POSTGRES_DB')}',
        modules={'models': ['__main__']}
    )
    await Tortoise.generate_schemas()

words_plus = ["konut", "konut projesi", "yeni proje", "yeni konut", "rezidans", "site", "toplu konut", "gayrimenkul", "emlak", "kentsel dönüşüm", "lansman", "proje lansmanı", "satışa çıktı", "satışa sunuldu", "satış başladı","satış başlangıcı", "ön satış", "ön talep", "ön kayıt", "ön rezervasyon", "topraktan satış", "topraktan sahip olma", "teslim tarihi", "teslim", "iskan alındı", "iskan", "ruhsat alındı", "ruhsat", "yapı ruhsatı", "imar", "fiyat listesi", "fiyatlar açıklandı", "kampanya", "indirim", "peşin", "peşinat", "taksit", "konut kredisi", "faiz oranı", "Emlak Konut", "TOKİ", "KİPTAŞ", "GYODER", "inşaat", "daire", "arsa", "bağımsız bölüm", "blok"]
words_minus = ["futbol", "maç", "derbi", "spor", "basketbol", "voleybol", "transfer", "gol", "e-spor", "dizi", "film", "sinema", "tiyatro", "magazin", "ünlü", "fenomen", "skandal", "dedikodu", "müzik", "konser", "festival", "kaza", "trafik kazası", "cinayet", "saldırı","angın", "deprem", "seçim", "parti", "siyaset", "miting", "kabine", "bakan", "cumhurbaşkanı", "meclis", "savaş","ordu","sınır", "turizm", "otel", "tatil", "uçak bileti", "seyahat", "gezi", "restoran","kafe", "yemek tarifi", "diyet","sağlık", "hastalık", "aşı", "eğitim", "sınav", "okul", "üniversite","teknoloji", "iPhone","Android","oyun", "borsa", "hava durumu", "meteoroloji", "trafik","kar","yağmur","ihale","belediye duyurusu", "canlı yayın", "foto galeri","video","izleyin"]



async def main():
    await init_db()
    existing_announcements = await News.all()
    titles = {announcement.title for announcement in existing_announcements}

    existing_projects = await Project.all()
    projects= {project.name for project in existing_projects}
    for i in infoRealEstate():
        if any(word in f"{i.get('title')} {i.get('description')} {i.get("content")}" for word in words_plus):
            if not any(word in f"{i.get('title')} {i.get('description')} {i.get('content')}" for word in words_minus):
                if i.get("title") not in titles:
                    name_project=await get_name(i.get("title"))
                    if name_project not in projects:
                       print(f"title = {i.get('title')} \n desc = {i.get('description')} \n cont= {i.get('content')}")
                       print("#" * 50)
                       break

                    # prjct = await Project.create(name=name_project)
                    # await News.create(
                    #     title=i.get("title"),
                    #     desc=i.get("description"),
                    #     cont=i.get("content"),
                    #     ts=parser.parse(i.get("time")),
                    #     project=prjct,
                    #     topic=await type_definition(i.get("description")+" "+i.get("content"))
                    # )



if __name__ == "__main__":
    asyncio.run(main())