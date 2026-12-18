# CNIT 381 Final Project — Automationauditors

**Team members:** Luke and Noah

## Project overview

This project demonstrates how Ansible, RESTCONF, Docker, and CI/CD can be used to automate a network consisting of three Cisco ISR 4331 routers and two Catalyst 3650 switches. Ansible is used to configure the devices and save configuration backups, while RESTCONF provides another way to retrieve and change switch interface information. A Python configuration generator validates IP addresses and generates device configurations using a Jinja2 template. GitHub Actions automatically runs the generator when changes are pushed to the repository.

## Network design

| Device | Management IP | Management interface |
| --- | --- | --- |
| Router1 | 10.0.0.1/24 | G0/0/0.10 |
| Router2 | 10.0.0.2/24 | G0/0/0.10 |
| Router3 | 10.0.0.3/24 | G0/0/0.10 |
| Switch1 | 10.0.0.4/24 | VLAN 10 |
| Switch2 | 10.0.0.5/24 | VLAN 10 |

The network uses EIGRP AS 100 and router-on-a-stick subinterfaces for VLAN 10. VLAN 10 is used for management, while VLANs 20 and 30 are designated for data and voice. Trunk connections carry VLAN traffic between the switches and routers.

## Run the Ansible playbooks

From the DEVASC VM, with Ansible installed and connectivity to the lab devices, run the following commands in order:

```bash
git clone https://github.com/Sp2icy/cnit381-final-automationauditors.git
cd cnit381-final-automationauditors
ansible-playbook -i inventory.ini playbooks/01_verify_connectivity.yml
ansible-playbook -i inventory.ini playbooks/02_base_config.yml
ansible-playbook -i inventory.ini playbooks/03_eigrp_config.yml
ansible-playbook -i inventory.ini playbooks/04_vlan_config.yml
ansible-playbook -i inventory.ini playbooks/05_services_config.yml
ansible-playbook -i inventory.ini playbooks/06_backup_config.yml
```

If the repository is already cloned, skip the clone command and enter the existing project folder.

| Playbook | Purpose |
| --- | --- |
| `01_verify_connectivity.yml` | Verifies connectivity to all five devices. |
| `02_base_config.yml` | Configures hostnames, management interfaces, and login banners. |
| `03_eigrp_config.yml` | Configures EIGRP and router loopback interfaces. |
| `04_vlan_config.yml` | Configures VLANs and trunking on both switches. |
| `05_services_config.yml` | Configures NTP and buffered logging. |
| `06_backup_config.yml` | Saves the running configuration of each device to `backups/`. |

## RESTCONF

With RESTCONF and HTTPS enabled on the lab switch, run the Python GET script from the repository root:

```bash
python3 restconf/restconf-get.py
```

The script retrieves interface information from the switch and displays the HTTP response and JSON data. Postman was also used to test GET and PUT requests, including the creation of a loopback interface. The lab uses a self-signed HTTPS certificate; production deployments should verify certificates and use securely stored credentials.

## CI/CD pipeline and Docker

The `config-pipeline/` directory contains the network intent (`devices.yml`), Jinja2 template, Python generator, dependencies, and Dockerfile. The generator checks for invalid or duplicate IP addresses before creating configuration files for all five devices.

To build and run the Docker image locally, with Docker running:

```bash
cd config-pipeline
docker build -t config-pipeline .
docker run --rm config-pipeline
```

The GitHub Actions workflow (`.github/workflows/network-ci.yml`) runs the generator on pushes and pull requests. A valid configuration produces the `device-configs` artifact, while a duplicate or invalid IP address causes the workflow to fail. The workflow validates and generates configurations; it does not deploy them to physical devices.

## Documentation

- [Whitepaper](documentation/whitepaper.pdf)
- [Network diagram](documentation/network_diagram.pdf)
- [Testing results](documentation/testing_results.md)
- [Testing results PDF preview](documentation/testing_results_preview.pdf)
