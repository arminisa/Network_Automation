from netmiko import ConnectHandler
from devices import router_list, router_commands, ip_add, intfs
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