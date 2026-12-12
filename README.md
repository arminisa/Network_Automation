# Network Automation Scripts

This repository contains Python scripts using the Netmiko library to automate Cisco switch configurations in a GNS3 topology.

## Scripts
- **access_port.py**: Configures access ports and enables PortFast.
- **trunk_ports.py**: Configures 802.1Q trunking on inter-switch links and verifies the status.
- **conf_hsrp.py**: Configures HSRP (Hot Standby Router Protocol) for VLAN 1 and VLAN 2 with load balancing and verifies the output.

## Topology
![Network Topology](images/network_automation.png)

## Script Outputs
### Access Ports
![Access Ports](images/conf_access.png)

### Trunk Ports
![Trunk Ports](images/conf_trunk.png)

### HSRP Configuration
![HSRP](images/conf_hsrp.png)
