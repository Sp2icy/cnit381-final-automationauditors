# CNIT 381 Final Project — Testing Results

**Team:** Luke and Noah (Automationauditors)

## 1. Ansible playbooks

The playbook recaps show no failed or unreachable devices in the respective targeted device groups.

### 01 — Verify connectivity

Ansible successfully communicated with all five network devices before configuration.

![Verify connectivity playbook recap](screenshots/01-verify-connectivity.png)

### 02 — Base configuration

The playbook configured hostnames, login banners, router management subinterfaces, and switch management SVIs.

![Base configuration playbook recap](screenshots/02-base-config.png)

### 03 — EIGRP and loopbacks

EIGRP was configured on all three routers. The output shows EIGRP neighbors and learned routes, followed by successful playbook recaps.

![EIGRP configuration playbook recap](screenshots/03-eigrp-config.png)

### 04 — VLANs and trunking

Ansible configured VLANs and trunking on both switches.

![VLAN configuration playbook recap](screenshots/04-vlan-config.png)

### 05 — Network services

The network services playbook configured buffered logging and NTP on the five devices.

![Network services playbook recap](screenshots/05-services-config.png)

### 06 — Configuration backups

The backup playbook completed for all five devices and saved their running configurations.

![Backup playbook recap](screenshots/06-backup-config.png)

## 2. Network verification

### EIGRP neighbors

The command `show eigrp address-family ipv4 neighbors` on Router1 shows two neighbors in AS 100: 10.0.0.2 and 10.0.0.3, both through G0/0/0.10.

![Router1 EIGRP neighbor table](screenshots/eigrp-neighbors.png)

### VLAN verification

The `show vlan brief` output from both switches shows VLAN 10 (MANAGEMENT), VLAN 20 (DATA), and VLAN 30 (VOICE) as active.

![VLAN verification on Switch1 and Switch2](screenshots/switch-vlans.png)

### Trunk verification

The `show interfaces trunk` output shows 802.1Q trunks on G1/0/1 and G1/0/2 on Switch1, and G1/0/1, G1/0/2, and G1/0/4 on Switch2. VLANs 10, 20, and 30 are active on those trunks at the time of the screenshot.

![Trunk verification on Switch1 and Switch2](screenshots/switch-trunks.png)

### Connectivity

Switch2 successfully received ping replies from all three routers on the management network.

![Switch2 ping tests to the three routers](screenshots/network-ping.png)

## 3. RESTCONF

### GET request

Postman returned HTTP 200 OK when retrieving interface information from Switch1 at 10.0.0.4. The response contained structured JSON data.

![RESTCONF GET returning 200 OK and interface JSON](screenshots/restconf-get.webp)

### PUT request

A RESTCONF PUT request to the Loopback1 interface endpoint on Switch1 returned HTTP 201 Created.

![RESTCONF PUT returning 201 Created](screenshots/restconf-put.webp)

### Switch verification

The command `show ip interface loopback1` confirmed that the newly created loopback was up, with its line protocol up and address 192.168.0.4/24. This was a temporary test interface; it was subsequently removed and is not part of the intended final network configuration.

![Switch1 verification of temporary RESTCONF loopback](screenshots/restconf-loopback.png)

The Python GET script is also included in the repository at [restconf/restconf-get.py](../restconf/restconf-get.py).

## 4. Docker

The configuration generator was run locally in Docker using the command below:

```bash
docker run --rm config-pipeline
```

![Docker container generating configurations](screenshots/docker-run.webp)

The generator reported that five device configurations were generated successfully.

![Successful Docker generator output](screenshots/docker-result.webp)

## 5. GitHub Actions / CI/CD

### Intentional failure

A duplicate IP address was deliberately introduced into the network intent file. The workflow history shows the duplicate-IP test failing, and the run details show that the generator exited with code 1. The earlier successful runs are also visible in the workflow history.

![Workflow history showing the intentional duplicate-IP test failure and earlier successful runs](screenshots/ci-workflow-history.webp)

![Failed workflow run showing generator exit code 1](screenshots/ci-failed-run.webp)

[View failed GitHub Actions run](https://github.com/Sp2icy/cnit381-final-automationauditors/actions/runs/48195705558)

### Successful run after correction

The duplicate IP address was corrected, and the workflow subsequently passed, producing the device-configs artifact.

[View successful GitHub Actions run after correcting the duplicate IP](https://github.com/Sp2icy/cnit381-final-automationauditors/actions/runs/48196131070)

![Successful GitHub Actions run after correcting the duplicate IP](screenshots/ci-successful-run.webp)

The workflow history shows run #5, “Fix duplicate IP and verify successful pipeline,” completed successfully.
