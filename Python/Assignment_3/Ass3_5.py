'''user the faker library to generate fake data such as event id, event no., timestamp, source ip address,
destination ip address, SHA-256 hashes, destination URL, user agent, protocol used and status of the 
action.'''

from faker import Faker
from datetime import datetime
import random

protocols=['TCP','UDP','ICMP','HTTP','SSH','FTP']
status=['Detected','blocke','in-progress']
fake=Faker()
Faker.seed(42)
n=10
loglist=[]
for i in range(n):
    protocol=random.choice(protocols)
    action=random.choice(status)
    eventid=fake.uuid4() #1it will generate a user unique id of 4 byte
    sourceip=fake.ipv4_public() # it will generate public ip address
    destip=fake.ipv4_private() # it will generate private ip address
    hash1=fake.sha256()
    url=fake.url()
    agent=fake.user_agent()
    loglist.append((eventid,sourceip,destip,hash1,url,agent))
print("log entries are ",loglist)