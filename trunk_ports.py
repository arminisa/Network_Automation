from netmiko import ConnectHandler
from devices import SW_list, trunk_ports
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
            connection.send_config_set([f'interface {intf}', 'switchport trunk encapsulation dot1q', 'switchport mode trunk',
                                        'switchport nonegotiate'])
            output= connection.send_command(f'show interface {intf} switchport')
            connection.send_command('show interface trunk')
            if 'Operational Mode: trunk' in output:
                print(f'interface {intf} is trunk')
            else:
               print(f'interface {intf} is not trunk.')  
        print(connection.send_command('show interface trunk'))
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
        if interfaces:
            conf_trunk_ports(name, params, interfaces)
if __name__ == '__main__':
    main()
