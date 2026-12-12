from netmiko import ConnectHandler
USERNAME = 'admin'
PASSWORD = 'pass'
SECRET = 'pass'

SW_list = {
    # 'SW-1': {'device_type': 'cisco_ios',
    #          'host': '192.168.1.10',
    #          'username': USERNAME,
    #          'password': PASSWORD,
    #          'secret': SECRET},
    # 'SW-2': {'device_type': 'cisco_ios',
    #              'host': '192.168.1.20',
    #              'username': USERNAME,
    #              'password': PASSWORD,
    #              'secret': SECRET},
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

SW3_commands = ['ip routing',
                'interface vlan 1',
                'no shutdown',
                'ip address 192.168.1.253 255.255.255.255.0',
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

def conf_HSRP(name, params, ):
    connection = None
    try :
        print(80*'=')
        print(f'Connecting to the {name}....')
        connection = ConnectHandler(**params)
        connection.enable()
        # connection.send_command(expect_string=r'[#>]')
        print(f'Connected to the {name}....')
        connection.send_config_set(vlans)
        if name == 'SW-3' :
            connection.send_config_set(SW3_commands)
        if name == 'SW-4':
            connection.send_config_set(SW4_commands)
        print(connection.send_command('show vlan brief'))
        print(80*'*')
        print(connection.send_command('show standby brief'))
        connection.save_config()

    except Exception as e :
        print(f'An error has occured: {e}')
    finally:
        if connection:
            connection.disconnect()
        
def main ():
    for name, params in SW_list.items():
        conf_HSRP(name, params)
if __name__ == '__main__':
    main()