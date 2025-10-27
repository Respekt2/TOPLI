from tortoise import Tortoise, models, fields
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

    class Meta:
        table = "project"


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

    existing_projects = await Project.all()
    projects= {project.name for project in existing_projects}
    for i in infoRealEstate():
        if i.get("title") not in titles:
            name_project=await get_name(i.get("title"))
            if name_project not in projects:
                prjct = await Project.create(name=name_project)
                await News.create(
                    title=i.get("title"),
                    desc=i.get("description"),
                    cont=i.get("content"),
                    ts=parser.parse(i.get("time")),
                    project=prjct,
                    topic=await type_definition(i.get("description")+" "+i.get("content"))
                )



if __name__ == "__main__":
    asyncio.run(main())