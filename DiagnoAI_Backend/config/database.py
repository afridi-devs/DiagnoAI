from pymongo import MongoClient
from gridfs import GridFS

def getDB():
    connection = MongoClient('mongodb://localhost:27017/')
    DataBase = connection['DiagnoAI']
    FilesStorage = GridFS(DataBase)
    
    return DataBase,FilesStorage
    
