from access_port import main as run_access
from trunk_ports import main as run_trunk
from conf_hsrp import main as run_hsrp
from conf_ospf import main as run_ospf


def main():
    phases =[ ('Access ports', run_access),
             ('Trunk Ports', run_trunk),
             ('HSRP', run_hsrp),
             ('OSPF', run_ospf)]
    
    print('='*80)
    print('Start Of Network Automation')
    print('='*80)

    for number, (phase_name, phase_function) in enumerate(phases, start=1):
        print(f'Starting phase {number}: {phase_name}')
        try:
            phase_function()
            print(f'Phase {number}: {phase_name} Completed')
        except Exception as e :
            print(f'Phase {number}: {phase_name} Failed: {e}')
            print('Network Automation Stopped.')
            return
    print('All Phases Completed Successfully')
    print('='*80)

if __name__ == '__main__':
    main()
    