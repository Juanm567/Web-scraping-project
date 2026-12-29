# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import pymongo
from itemadapter import ItemAdapter

class MongoPipeline:
    collection_name = "books"
    def __init__(self,mongo_uri,mongo_db):
        self.mongo_uri = mongo_uri
        self.mongo_db = mongo_db
    @classmethod
    def from_crawler(cls,crawler): # cls allows us to access the class itself, rather than an instance of the class. 
        return cls( # returns an instance of the class with the specified parameters.
            mongo_uri= crawler.settings.get("MONGO_URI"),
            mongo_db = crawler.settings.get ("MONGO_DATABASE"),
        )
    def open_spider(self, spider):# called when spider is opened
        self.client = pymongo.MongoClient(self.mongo_uri) # creates instance of MongoClient in the Pymongo module to connect to the MongoDB server
        self.db = self.client[self.mongo_db] # create a database object from the Mongoclient object
    def close_spider(self, spider): 
        self.client.close() # closes the connection to the MongoDB server
class BooksPipeline:
    def process_item(self, item):
        return item
