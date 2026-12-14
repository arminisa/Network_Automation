import os
from dotenv import load_dotenv
load_dotenv()
USERNAME= os.getenv('USERNAME')
PASSWORD= os.getenv('PASSWORD')
SECRET= os.getenv('SECRET')

if not all([USERNAME, PASSWORD, SECRET]):
    raise ValueError("Missing credentials in .env file")

router_list= {
    'R-1':{'device_type': 'cisco_ios',
           'host': '192.168.1.101',
           'username': USERNAME,
           'password': PASSWORD,
           'secret': SECRET},
    'R-2':{'device_type': 'cisco_ios',
               'host': '192.168.1.102',
               'username': USERNAME,
               'password': PASSWORD,
               'secret': SECRET}}

router_commands= {
    'R-1':['router ospf 1', 'router-id 1.1.1.1'],
    'R-2':['router ospf 1', 'router-id 2.2.2.2']}

interface = 'interface gi 2/0'

ip_add= {'R-1': [interface, 'no shutdown', 'ip address 10.0.0.1 255.255.255.252'],
         'R-2': [interface, 'no shutdown', 'ip address 10.0.0.2 255.255.255.252']}

SW_list = {
    'SW-1': {'device_type': 'cisco_ios',
             'host': '192.168.1.10',
             'username': USERNAME,
             'password': PASSWORD,
             'secret': SECRET},
    'SW-2': {'device_type': 'cisco_ios',
                 'host': '192.168.1.20',
                 'username': USERNAME,
                 'password': PASSWORD,
                 'secret': SECRET},
    'SW-3': {'device_type': 'cisco_ios',
                 'host': '192.168.1.253',
                 'username': USERNAME,
                 'password': PASSWORD,
                 'secret': SECRET},
    'SW-4': {'device_type': 'cisco_ios',
                 'host': '192.168.1.254',
                 'username': USERNAME,
                 'password': PASSWORD,
                 'secret': SECRET}}

SW3_commands = ['ip routing',
                'interface vlan 1',
                'no shutdown',
                'ip address 192.168.1.253 255.255.255.0',
                'standby 1 ip 192.168.1.250',
                'standby 1 priority 150',
                'standby 1 preempt',
                'exit',
                 #vlan 2
                 'interface vlan 2',
                 'no shutdown',
                 'ip address 192.168.2.252 255.255.255.0',
                  'standby 2 ip 192.168.2.250',
                  'standby 2 priority 100',
                  'standby 2 preempt',
                  'exit' ]

SW4_commands = ['ip routing',
                'interface vlan 1',
                'no shutdown',
                'ip address 192.168.1.254 255.255.255.0',
                'standby 1 ip 192.168.1.250',
                'standby 1 priority 100',
                'standby 1 preempt',
                'exit',
                #vlan 2
                'interface vlan 2',
                'no shutdown',
                'ip address 192.168.2.254 255.255.255.0',
                'standby 2 ip 192.168.2.250',
                'standby 2 priority 150',
                'standby 2 preempt',
                'exit']

vlans= ['vlan 1', 'name IT', 'vlan 2', 'name HR']


trunk_ports = {'SW-1': ['gi 0/0', 'gi 0/1', 'gi 0/2'],
                'SW-2': ['gi 0/0', 'gi 0/1', 'gi 0/2'],
                'SW-3': ['gi 0/0', 'gi 0/1', 'gi 0/2'],
                'SW-4': ['gi 0/0', 'gi 0/1', 'gi 0/2']}

access_ports = {'SW-1': ['gi 1/0', 'gi 2/0'],
                'SW-2': ['gi 1/0', 'gi 2/0'],
                'SW-3': ['gi 1/0', 'gi 2/0'],
                'SW-4': ['gi 1/0', 'gi 2/0']}

