from tortoise import Tortoise, models, fields
from tortoise.contrib.pydantic import pydantic_model_creator
from dateutil import parser
import asyncio
from parser import infoRealEstate
from dotenv import load_dotenv
from os import getenv as env
load_dotenv()

class News(models.Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=255)
    desc = fields.TextField()
    cont = fields.TextField(null=True)
    ts = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "news"


async def init_db():
    await Tortoise.init(
        db_url=f'postgres://{env('POSTGRES_USER')}:{env('POSTGRES_PASSWORD')}@localhost:{env('POSTGRES_PORT')}/{env('POSTGRES_DB')}',
        modules={'models': ['__main__']}
    )
    await Tortoise.generate_schemas()


async def main():
    await init_db()
    existing_announcements = await News.all()
    titles = {announcement.title for announcement in existing_announcements}
    for i in infoRealEstate():
        if i.get("title") not in titles:
            await News.create(
                title=i.get("title"),
                desc=i.get("description"),
                cont=i.get("content"),
                ts=parser.parse(i.get("time")),
            )



if __name__ == "__main__":
    asyncio.run(main())