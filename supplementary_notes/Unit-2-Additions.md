# Supplementary Notes for Unit 2: Virtualization & Load Balancing

These notes serve as additions based on professor presentations and class examples, without modifying the original Unit 2 study guide.

---

## 1. Min-Max and Min-Min Scheduling (Numerical Examples)

### Min-Max Scheduling (Johnson's Algorithm for 2-machine flow shop)
- **Problem:** Schedule multiple jobs across 2 machines to minimize the maximum completion time (makespan or $C_{max}$).
- **Algorithm Rules:**
  1. Find the minimum processing time $\min(p_{1j}, p_{2j})$ for all jobs $j$.
  2. If the minimum time is on **Machine 1**, schedule that job **first** (earliest available position).
  3. If the minimum time is on **Machine 2**, schedule that job **last** (latest available position).
  4. Remove the scheduled job and repeat until all jobs are placed.
- **Goal:** Minimizes $C_{max}$ efficiently.

### Min-Min Scheduling Algorithm
- **Definition:** Assigns tasks to the resource where they finish earliest. It is a greedy algorithm often used in grid and cloud computing.
- **Algorithm Rules:**
  1. For each unassigned task $i$ and resource $j$, compute the Completion Time: 
     $$CT[i][j] = ET[i][j] + AvailTime[j]$$
     *(where ET is Execution Time and AvailTime is the time when the resource becomes available).*
  2. Find the **global minimum** $CT$ among all tasks and resources.
  3. Assign that specific task to that specific resource.
  4. Update the resource's $AvailTime$.
  5. Repeat until all tasks are assigned.

---

## 2. Practical Implementation: VM Migration with QEMU/KVM on Ubuntu

This section details the practical steps to configure and migrate a VM using KVM/QEMU on Ubuntu.

### Step 1: Check Virtualization Support
Verify if the CPU supports hardware virtualization (Intel VT-x `vmx` or AMD-V `svm`):
```bash
egrep -c '(vmx|svm)' /proc/cpuinfo
```
Check if KVM is supported:
```bash
kvm-ok
# If missing, install with: sudo apt install cpu-checker
```

### Step 2: Install QEMU/KVM
Update packages and install virtualization tools:
```bash
sudo apt update
sudo apt install qemu-kvm virt-manager virtinst libvirt-clients bridge-utils libvirt-daemon-system
```
Start and enable the `libvirtd` service:
```bash
sudo systemctl enable --now libvirtd
sudo systemctl status libvirtd
```
Add user to the `kvm` and `libvirt` groups:
```bash
sudo usermod -aG kvm $USER
sudo usermod -aG libvirt $USER
```

### Step 3: Launch Virtual Machine Manager
Open the GUI tool to manage VMs:
```bash
sudo virt-manager
```

### Step 4: Create a Virtual Machine
1. Open Virtual Machine Manager and click the "Create a new virtual machine" icon.
2. Select **Local install media (ISO image or CDROM)**.
3. Browse and select your ISO file (e.g., Fedora Live ISO).
4. Specify Memory (RAM) and number of CPU cores.
5. Specify the Virtual Disk size.
6. Review settings and click **Finish**.

### Step 5: VM Migration Setup
1. Have two Ubuntu VMs running Virtual Machine Manager and KVM.
2. In Virtual Machine Manager, click **File > Add Connection**.
3. Enter the IP address of the target VM to establish a connection.
4. Right-click the running VM to be migrated and select **Migrate**. Choose the target host connection.
