from enum import IntEnum
from tortoise import models, fields

class Topic(IntEnum):
    SALES_START = 1
    PRESALES = 2
    CONSTRUCTION_START = 3
    PROMOTION = 4
    OTHER = 5
    NOT_ISTANBUL = 6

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