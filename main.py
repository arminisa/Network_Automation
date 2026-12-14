from access_port import main as run_access
from trunk_ports import main as run_trunk
from conf_hsrp import main as run_hsrp
from conf_ospf import main as run_ospf


def main():
    print('='*80)
    print('Start Of Network Automation')
    print('='*80)
    try:
        print('Configuring Phase 1 of 4 (Access, Portfast ....)')
        run_access()
    
        print('Configuring Phase 2 of 4 (Trunk ....)')
        run_trunk()

        print('Configuring Phase 3 of 4 (HSRP) ... ')
        run_hsrp()

        print('Configuring Phase 4 of 4 (OSPF)')
        run_ospf()
        
        print('All of the phase are successfully configured')
        print('='*80)
    except Exception as e :
        print(f'An error has occured : {e}')
if __name__ == '__main__':
    main()