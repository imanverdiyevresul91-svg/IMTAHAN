import uuid
import datetime

def id_yarat():
    return str(uuid.uuid4())[:8]

def bugunun_tarixi():
    return str(datetime.date.today())