from pymongo import MongoClient

client = MongoClient('localhost', 27017)
db = client['apartmani']

apartman_collection = db['apartman']
korisnik_collection = db['korisnik']
ponuda_collection = db['ponuda']
recenzija_collection = db['recenzija']
grad_collection = db['grad']
cijena_collection = db['cijena']
slika_collection = db['slika']