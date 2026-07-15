from elasticsearch import Elasticsearch
from app.config import ELASTIC_URL
# create an instance of the Elasticsearch client
es = Elasticsearch(ELASTIC_URL)
