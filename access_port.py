from netmiko import ConnectHandler
from devices import SW_list, access_ports

def conf_access_ports(name, params, interfaces):
    connection = None
    try:
        print(80* '=')
        print(f'Connecting to device {name}... \n')
        connection = ConnectHandler(**params)
        connection.enable()
        connection.send_command(f'hostname {name}', expect_string =r'[#>]')
        print(f'Connected to {name}.... \n')
        for intf in interfaces:
            connection.send_config_set([f'interface {intf}', 'switchport mode access', 'spanning-tree portfast',])
            output= connection.send_command(f'show running interface {intf} ')
            if 'spanning-tree portfast edge' in output:
                print(f'Portfast Is Enabeld On {intf}')
            else:
                print(f'portfast Is Not Enabled On {intf}.')
        connection.save_config()
        print(f'Configuration Saved On {name}.')
    except Exception as e :
        print(f'An error has occured ! : {e}')
        raise
    finally:
        if connection:
            connection.disconnect()
def main ():
    for name, params in SW_list.items():
        interfaces = access_ports.get(name, [])
        if interfaces:
            conf_access_ports(name, params, interfaces)
if __name__ == '__main__':
    main()
