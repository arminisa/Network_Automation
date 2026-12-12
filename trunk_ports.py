from netmiko import ConnectHandler
USERNAME = 'admin'
PASSWORD = 'pass'
SECRET = 'pass'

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
                 'secret': SECRET},
}

trunk_ports = {'SW-1': {'interface gi 0/0', 'interface gi 0/1', 'interface gi 0/2'},
                'SW-2': {'interface gi 0/0', 'interface gi 0/1', 'interface gi 0/2'},
                'SW-3': {'interface gi 0/0', 'interface gi 0/1', 'interface gi 0/2'},
                'SW-4': {'interface gi 0/0', 'interface gi 0/1', 'interface gi 0/2'}}

access_ports = {'SW-1': {'interface gi 1/0', 'interface gi 2/0'},
                'SW-2': {'interface gi 1/0', 'interface gi 2/0'},
                'SW-3': {'interface gi 1/0', 'interface gi 2/0'},
                'SW-4': {'interface gi 1/0', 'interface gi 2/0'}}

def conf_trunk_ports(name, params, interfaces):
    connection = None
    try:
        print(80* '=')
        print(f'Connecting to device {name}... \n')
        connection = ConnectHandler(**params)
        connection.enable()
        connection.send_command(f'hostname {name}', expect_string =r'[#>]')
        print(f'Connected to {name}.... \n')
        for intf in interfaces:
            connection.send_config_set([f'{intf}', 'switchport trunk encapsulation dot1q', 'switchport mode trunk',
                                        'no nego'])
            output= connection.send_command(f'show {intf} switchport')
            print(connection.send_command('show int tr'))
            if 'Operational Mode: trunk' in output:
                print(f'port {intf} is trunk')
            else:
                print(f'{intf} is not trunk.')
            
        
        connection.save_config()
        print(f'Configuration Saved On {name}.')
    except Exception as e :
        print(f'An error has occured ! : {e}')
    finally:
        if connection:
            connection.disconnect()
def main ():
    for name, params, in SW_list.items():
        interfaces = trunk_ports.get(name, [])
        conf_trunk_ports(name, params, interfaces)
if __name__ == '__main__':
    main()
