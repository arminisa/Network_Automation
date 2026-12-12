from netmiko import ConnectHandler
USERNAME=  'admin'
PASSWORD= 'pass'
SECRET= 'pass'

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
               'secret': SECRET}
}
router_commands= {
    'R-1':['router ospf 1', 'router-id 1.1.1.1'],
    'R-2':['router ospf 1', 'router-id 2.2.2.2']
}
intfs= 'interface gi 2/0'
ip_add= {'R-1': [intfs, 'no shutdown', 'ip address 10.0.0.1 255.255.255.0'],
         'R-2': [intfs, 'no shutdown', 'ip address 10.0.0.2 255.255.255.0']}


def conf_ospf(name, params, interfaces):
    connection = None
    try:
        print(f'Connecting to {name}...')
        connection = ConnectHandler(**params)
        connection.enable()
        print(f'Connected to {name}!')
        connection.send_config_set(f'hostname {name}')
        connection.send_config_set(ip_add[name])
        print(f'Sending ospf commads to {name}')
        for item in ip_add:
            if name== 'R-1':
                connection.send_config_set(ip_add['R-1']) 
            elif name == 'R-2':
                connection.send_config_set(ip_add['R-2'])
        connection.send_config_set(router_commands[name])
        print(connection.send_command('show ip  ospf ne'))
        print(80*'=')
    except Exception as e:
        print(f'An error has occured : {e}')
    finally:
        if connection:
            connection.disconnect()
def main ():
    for name, params in router_list.items():
        interfaces = intfs
        conf_ospf(name, params,interfaces) 
if __name__ == '__main__':
    main ()       