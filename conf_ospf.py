from netmiko import ConnectHandler
from devices import router_list, router_commands, ip_add, interface
def conf_ospf(name, params):
    connection = None
    try:
        print(f'Connecting to {name}...')
        connection = ConnectHandler(**params)
        connection.enable()
        print(f'Connected to {name}!')
        connection.send_config_set(f'hostname {name}')
        print(f'Sending ospf commads to {name}')
        connection.send_config_set(ip_add[name])
        connection.send_config_set(router_commands[name])
        print(connection.send_command('show ip  ospf ne'))
        print(80*'=')
    except Exception as e:
        print(f'An error has occured : {e}')
        raise
    finally:
        if connection:
            connection.disconnect()
def main ():
    for name, params in router_list.items():
        conf_ospf(name, params) 
if __name__ == '__main__':
    main ()
    