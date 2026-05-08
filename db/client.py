from pymongo import MongoClient


db_client = MongoClient("mongodb://localhost:27017").local


### Ejecucion: sudo mongod --dbpath */path/to/your/db* --port 27017
## Conexion: mongodb://localhost:27017/

#Start-Service MongoDB
#Stop-Service MongoDB