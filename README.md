# Network Automation with Python and Netmiko

## Project Overview

This project demonstrates the automation of Cisco network device configuration using Python and the Netmiko library.

The project was developed in a GNS3 lab environment to automate repetitive network configuration tasks across multiple Cisco routers and switches.

The automation workflow covers Layer 2 switching configuration, gateway redundancy, and dynamic routing.

## Project Objectives

- Automate Cisco network configuration using Python.
- Establish SSH connections to network devices using Netmiko.
- Configure access ports and trunk links.
- Configure HSRP for gateway redundancy.
- Configure OSPF between routers.
- Organize automation tasks into reusable Python modules.
- Implement basic exception handling and connection cleanup.

## Network Topology

The project uses a virtual network lab built with GNS3.

The lab includes:

- Four Cisco switches (SW-1, SW-2, SW-3, SW-4).
- Two Cisco routers (R-1, R-2).
- Multiple VLANs.
- Access and trunk links.
- HSRP configuration on SW-3 and SW-4.
- OSPF routing between R-1 and R-2.

*Network topology diagram: Add the GNS3 topology screenshot to the `images/` directory and reference it here.*

<!-- Replace topology.png with the actual image filename. -->
![Network Topology](images/network_automation.png)

## Technologies Used

- Python
- Netmiko
- Cisco IOS
- GNS3
- SSH
- VLANs
- IEEE 802.1Q
- Spanning Tree Protocol (STP)
- HSRP
- OSPF

## Project Structure

```text
Network_Automation/
│
├── access_port.py
├── trunk_ports.py
├── conf_hsrp.py
├── conf_ospf.py
├── devices.py
├── main.py
├── images/
└── README.md
```

## Automation Modules

### 1. Access Port Configuration — `access_port.py`

Automates access port configuration on Cisco switches.

Main tasks:

- Connects to switches through SSH.
- Configures interfaces in access mode.
- Enables Spanning Tree PortFast.
- Checks the interface configuration.
- Saves the configuration.

### 2. Trunk Port Configuration — `trunk_ports.py`

Automates trunk link configuration.

Main tasks:

- Establishes SSH connections to switches.
- Configures IEEE 802.1Q trunk encapsulation where supported.
- Enables trunk mode.
- Disables DTP negotiation using `switchport nonegotiate`.
- Displays trunk interface information.
- Saves the configuration.

### 3. HSRP Configuration — `conf_hsrp.py`

Automates HSRP configuration on SW-3 and SW-4.

Main tasks:

- Creates the required VLANs.
- Applies HSRP configuration.
- Configures Active and Standby roles.
- Uses priority and preemption settings.
- Verifies HSRP status using `show standby brief`.

### 4. OSPF Configuration — `conf_ospf.py`

Automates OSPF configuration on R-1 and R-2.

Main tasks:

- Configures router hostnames.
- Applies interface IP configurations.
- Applies OSPF router configuration.
- Displays OSPF neighbor information.

## Main Automation Controller — `main.py`

The `main.py` script acts as the main entry point of the project.

It executes the automation modules in the following order:

1. Access Port Configuration
2. Trunk Port Configuration
3. HSRP Configuration
4. ![HSRP Verification](images/conf_hsrp.png)
5. OSPF Configuration
6. ![HSRP Verification](images/conf_ospf.png)

Exception handling is implemented to detect errors and stop the automation workflow when an unhandled error occurs.

## Prerequisites

Before running the project, make sure you have:

- Python installed.
- GNS3 or access to compatible Cisco devices.
- SSH enabled on the network devices.
- IP connectivity between the automation host and network devices.
- Valid device credentials.
- Netmiko installed.

## Installation

Clone the repository:

```bash
git clone https://github.com/arminisa/Network_Automation.git
```

Navigate to the project directory:

```bash
cd Network_Automation
```

Install Netmiko:

```bash
python -m pip install netmiko
```

## Device Configuration

Device connection parameters and automation commands are maintained in `devices.py`.

Before running the scripts, configure the appropriate:

- Device IP addresses.
- SSH usernames and passwords.
- Enable passwords, if required.
- Interface names.
- Access and trunk interface assignments.
- VLAN configuration.
- HSRP parameters.
- OSPF parameters.

**Security note:** Do not publish real passwords, enable secrets, or other sensitive credentials in a public repository. Use environment variables or another secure credential-management method.

## How to Run

Run the main automation script:

```bash
python main.py
```

The script executes the configuration phases sequentially and displays the execution status.

Individual modules can also be executed separately when troubleshooting or testing:

```bash
python access_port.py
python trunk_ports.py
python conf_hsrp.py
python conf_ospf.py
```

## Verification Commands

The following Cisco IOS commands can be used to verify the resulting configurations and operational states.

| Feature | Verification Command |
|---|---|
| Access Ports | `show interfaces switchport` |
| PortFast | `show spanning-tree interface detail` |
| Trunk Links | `show interfaces trunk` |
| VLANs | `show vlan brief` |
| HSRP | `show standby brief` |
| OSPF Neighbors | `show ip ospf neighbor` |
| OSPF Routes | `show ip route ospf` |

## Error Handling

Basic exception handling is implemented in the automation modules.

The project uses:

- `try` and `except` to catch execution errors.
- `raise` to propagate unhandled errors to the main controller.
- `finally` to disconnect SSH sessions when execution finishes or fails.

In the current implementation, an unhandled device error can stop the overall automation workflow.

## Future Improvements

Planned improvements include:

- Device-level success and failure reporting.
- A consolidated Network Automation execution report.
- Configuration verification after each phase.
- Logging to external files.
- Secure credential management.
- Improved recovery and error-handling mechanisms.
- Support for additional network automation tasks.

## Author

**Armin Isa**

GitHub: [https://github.com/arminisa](https://github.com/arminisa)

Project Repository: [Network_Automation](https://github.com/arminisa/Network_Automation)

---

*This project is part of my practical learning journey in Enterprise Networking, Python, and Network Automation.*
