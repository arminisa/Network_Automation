from netmiko import ConnectHandler
from devices import SW_list, SW3_commands, SW4_commands, vlans
def conf_HSRP(name, params ):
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
        elif name == 'SW-4':
            connection.send_config_set(SW4_commands)
        print(connection.send_command('show vlan brief'))
        print(80*'*')
        print(connection.send_command('show standby brief'))
        connection.save_config()

    except Exception as e :
        print(f'An error has occured: {e}')
        raise
    finally:
        if connection:
            connection.disconnect()
        
def main ():
    for name, params in SW_list.items():
        conf_HSRP(name, params)
if __name__ == '__main__':
    main()
    