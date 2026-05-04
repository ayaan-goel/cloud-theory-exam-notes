# Unit 2: Virtualization and Load Balancing

> **Exam Tip:** Focus on types of virtualization, hypervisor types, VM migration methods (especially Pre-Copy vs Post-Copy), and load balancing algorithms (Max-Min, Min-Min).

---

## Table of Contents
1. [What is Virtualization?](#1-what-is-virtualization)
2. [Types of Virtualization](#2-types-of-virtualization)
3. [Hypervisors — Type I and Type II](#3-hypervisors--type-i-and-type-ii)
4. [VM vs Containers](#4-vm-vs-containers)
5. [Moving VMs (VM Migration)](#5-moving-vms-vm-migration)
6. [Pros and Cons of Virtualization](#6-pros-and-cons-of-virtualization)
7. [Virtualization Technology Examples](#7-virtualization-technology-examples)
8. [Scheduling in Cloud](#8-scheduling-in-cloud)
9. [Load Balancing Techniques](#9-load-balancing-techniques)

---

## 1. What is Virtualization?

> 📖 *Source: Manish Sir's Virtualization.pdf (Unit-2)*

**Virtualization** is the formation of a virtual computer inside a real (physical) computer. It is an **abstraction layer above the hardware layer** that allows multiple Operating Systems to run simultaneously on a single physical machine.

### History
- Introduced by **IBM in the 1960s** for mainframe computers that were heavily underutilized.
- Technology became dormant when desktop computers became cheap.
- Revived with **utility computing** and **cloud computing**.

### Key Idea
- Divides physical hardware into **multiple segments**.
- Each segment can be operated **independently**.
- Allows **several OS to run concurrently** on a single Physical Machine (PM).

### Virtual Machine Monitor (VMM) / Hypervisor
- The **virtualization layer** is the middleware between underlying hardware and virtual machines.
- Also known as **Virtual Machine Monitor (VMM)** or **Hypervisor**.
- Can access all physical devices (memory, disk, CPU) and control all aspects of VMs.

---

## 2. Types of Virtualization

> 📖 *Source: Manish Sir's Virtualization.pdf — Virtualization Ranging from Hardware to Applications in Five Abstraction Levels*

Virtualization can be classified at **five abstraction levels**:

### 2.1 ISA-Level Virtualization (Instruction Set Architecture)
- **Definition:** Runs programs written for one processor on a **different processor** by translating instructions.
- **Example:** Running MIPS binaries on an x86 host using emulation.
- **Typical Systems:** Bochs, QEMU, Crusoe, BIRD, Dynamo
- ✅ **Advantage:** Runs legacy binary code on new hardware; best application flexibility.
- ❌ **Disadvantage:** One source instruction may need tens/hundreds of native instructions → **slow**.

### 2.2 Hardware Abstraction Level Virtualization
- **Definition:** Virtualization performed **directly on top of hardware**; generates virtual hardware environments for VMs.
- **Typical Systems:** VMware, Virtual PC, Denali, Xen
- ✅ **Advantage:** Higher performance; good application isolation.
- ❌ **Disadvantage:** Very expensive to implement (high complexity).

### 2.3 OS-Level Virtualization (Container-Based)
- **Definition:** Abstraction layer between the OS and user applications; creates **isolated containers** on a single OS instance.
- All containers **share the host kernel** — no separate kernel per container.
- **Typical Systems:** Docker, LXC, OpenVZ, Linux VServer, BSD Jails, Solaris Zones, Ensim's VPS, FVM
- ✅ **Advantages:**
  - Minimal startup/shutdown cost
  - Low resource requirements
  - High scalability
- ❌ **Disadvantages:**
  - All VMs must have the **same or similar guest OS**
  - Poor application flexibility and isolation

### 2.4 Library Support Level Virtualization
- **Definition:** Allows applications written for one OS to run on another without creating a full VM, by **translating API calls**.
- Done via **API call interception and remapping**.
- **Typical Systems:** Wine, WAB, LxRun, VisualMainWin
- ✅ **Advantage:** Very low implementation effort.
- ❌ **Disadvantage:** Poor application flexibility and isolation; only supported APIs can run.

### 2.5 User-Application Level Virtualization
- **Definition:** An application itself **behaves like a virtual machine** — sits as an app on top of an OS.
- **Typical Systems:** JVM (Java Virtual Machine), .NET CLI, Docker
- ✅ **Advantage:** Best application isolation.
- ❌ **Disadvantage:** Low performance; limited hardware access; high implementation complexity.

---

## 3. Hypervisors — Type I and Type II

> 📖 *Source: Manish Sir's Virtualization.pdf*

A **hypervisor** is a program that enables you to host several different virtual machines on a single hardware. It allocates processor, memory, and resources to VMs.

### Type I — Bare Metal / Native Hypervisor
- Runs **directly on the physical hardware** of the system (no underlying OS needed).
- Guest OS and applications run **on top of the hypervisor**.
- **Examples:** Microsoft Hyper-V, VMware ESX/ESXi, Oracle VM Server for x86, KVM, Citrix XenServer
- ✅ Problems in one VM do **NOT affect** other VMs.
- ✅ **Faster and more efficient** — no OS layer overhead.
- ✅ **More secure** than Type II.

### Type II — Hosted / Embedded Hypervisor
- Runs **within a host OS** — it runs as an application on the host OS.
- Completely **dependent on host OS** for operations.
- **Examples:** VMware Workstation, Microsoft Virtual PC, Oracle VirtualBox
- ✅ Much **easier to set up** than bare metal.
- ✅ Compatible with **broader range of hardware**.
- ❌ Any problem in host OS **affects the entire system**, including the hypervisor.

### Comparison Table

| Feature | Type I (Bare Metal) | Type II (Hosted) |
|---|---|---|
| Runs on | Physical hardware directly | On top of host OS |
| Performance | Higher (faster) | Lower (OS overhead) |
| Security | More secure | Less secure |
| Setup | Complex | Easy |
| Examples | Hyper-V, ESXi, KVM | VirtualBox, VMware Workstation |

### Monolithic vs Microkernel Hypervisor Architecture

| Architecture | Description | Examples |
|---|---|---|
| **Monolithic** | Includes all (changeable + unchangeable) functionality (device drivers, memory mgmt, scheduling) | VMware ESX Server |
| **Microkernel** | Includes only basic, unchangeable functionality (memory mgmt, process mgmt, scheduling) | Xen, Hyper-V |

---

## 4. VM vs Containers

> 📖 *Source: Manish Sir's Virtualization.pdf + Rajeev Sir's Unit-2(1).pdf*

### Virtual Machines (VMs)
- Hypervisor-based virtualization **emulates hardware**.
- Can run **any OS on top of any other** (e.g., Windows on Linux).
- Both guest and host OS have their **own kernel**.
- Communication between guest and host is through the **hypervisor abstraction layer**.
- ✅ **High level of isolation and security**.
- ❌ **Slower** — significant performance overhead due to hardware emulation.

### Containers
- Products of **OS-level virtualization**.
- Provide a **lightweight virtual environment** — groups and isolates processes and resources (memory, CPU, disk).
- Processes inside a container **cannot see** processes or resources outside it.
- **Types:**
  - **OS Containers:** Virtual environments that share host kernel but provide **user space isolation** (LXC, OpenVZ, BSD Jails, Solaris Zones).
  - **Application Containers:** Designed to package and run a **single service** (Docker, Rocket).

### VM vs Container Summary Table

| Feature | Virtual Machines | Containers |
|---|---|---|
| Virtualization | Hardware-level (hypervisor) | OS-level (shared kernel) |
| Performance | Slower (hardware emulation) | Faster (minimal overhead) |
| Isolation | Strong (separate kernel) | Weaker (shared kernel) |
| Startup time | Slower | Near-instant |
| Size | Large (full OS) | Small (just the app + libs) |
| Security | Higher | Lower |
| Examples | VMware, VirtualBox, Hyper-V | Docker, LXC |

---

## 5. Moving VMs (VM Migration)

> 📖 *Source: Rajeev Sir's Unit-2(2).pdf — Virtual Machine Migration section*

**VM Migration** is the process of transferring the **complete state** (all memory pages + CPU state) of a VM from one physical machine (PM) to another PM.

### Why Migrate?
1. **Load Balancing** — Move VMs from overloaded PM to underloaded PM.
2. **Server Consolidation** — Move all VMs off an underloaded PM to save power.
3. **Hotspot Mitigation** — Redistribute load when resource demand spikes.

### Migration Concepts
- **Downtime:** Time during which the VM is unavailable/paused.
- **Total Migration Time:** Total time for the entire migration process.
- **Dirty Pages:** Memory pages modified during migration (called **Writable Working Set — WWS**).

### 5.1 Pure Stop-and-Copy (Suspended and Copy)
> 📖 *Source: Rajeev Sir's Unit-2(2).pdf*

1. **Stop** the VM on the source PM.
2. **Copy** all memory pages and CPU states to destination PM.
3. **Resume** the VM on the destination PM.

- ✅ **Minimizes total migration time.**
- ❌ **Downtime is proportional to VM size** and network bandwidth available.
- ❌ Long downtime for large VMs.

### 5.2 Pre-Copy Approach (Live Migration)

1. **Round 1:** Copy **ALL** memory pages to destination while VM is still running.
2. **Dirty pages** (modified during transfer) are tracked → transferred in next round.
3. Process repeats until WWS size ≤ predefined threshold (e.g., 1 MB) or max iterations reached.
4. **Final step:** Stop VM at source, transfer remaining pages + CPU state, resume at destination.

- ✅ **Minimum downtime** (VM is live during most of the transfer).
- ❌ **High total migration time** (multiple rounds of dirty page transfer).
- ✅ **More reliable** than post-copy — source keeps updated copy; can recover if destination fails.

### 5.3 Post-Copy Approach

1. **Suspend** the VM at source.
2. Copy **minimal CPU state** to destination.
3. **Resume VM at destination** immediately.
4. **Fetch memory pages from source on-demand** as they are needed.

- ✅ Each memory page transferred **at most once** — no duplicate transmission.
- ✅ **Minimum downtime.**
- ❌ **If destination fails, VM is lost** (source no longer has the data).
- ❌ High total migration time if many pages are demanded.

### 5.4 Hybrid Approach
Combines **Pre-Copy** and **Post-Copy** to balance downtime and migration time. Used when:
> dirty page transfer rate is larger than dirty page growth rate.

### Migration Method Comparison Table

| Method | Downtime | Total Migration Time | Reliability |
|---|---|---|---|
| Stop-and-Copy | High (proportional to VM size) | Low | High |
| Pre-Copy | Low | High | High (source retains copy) |
| Post-Copy | Low | Medium | Lower (no source backup) |

### Other Migration Aspects
- **File Migration:** Use a Global File System (GFS) across all machines; only relevant VM files are copied locally.
- **Network Migration:** Unsolicited ARP reply announces new IP location on switched LAN; VM keeps original MAC address.
- **Managed Migration:** Third-party manages the migration process.
- **Self Migration:** The VM/process decides when and where to migrate on its own.

---

## 6. Pros and Cons of Virtualization

> 📖 *Source: Manish Sir's Virtualization.pdf + Self-compiled summary*

### ✅ Advantages
1. **Better resource utilization** — Multiple VMs on a single physical server.
2. **Server consolidation** — Fewer physical machines needed → saves space and energy.
3. **Fault isolation** — Problem in one VM doesn't affect others.
4. **Dynamic scalability** — Scale resources up/down based on demand.
5. **Hardware independence** — Run different OS on same hardware.
6. **Cost savings** — Less hardware, power, cooling costs.
7. **Disaster recovery** — Easy backup and restore of VM snapshots.

### ❌ Disadvantages
1. **Performance overhead** — Virtualization layer adds latency.
2. **Security risks** — Hypervisor is a target; VM escape attacks.
3. **Complexity** — Managing many VMs is complex.
4. **Single point of failure** — If hypervisor fails, all VMs on that host fail.
5. **Licensing costs** — Some hypervisor software is expensive.

---

## 7. Virtualization Technology Examples

> 📖 *Source: Manish Sir's Virtualization.pdf — XEN Architecture sections*

### 7.1 XEN Architecture
- Xen is a **Type I (bare metal) hypervisor** using a **microkernel architecture**.
- Runs on x86, x86_64, ARM architectures.
- **Key Components:**
  - **Domain 0 (Dom0):** Privileged VM with direct hardware access; controls other VMs.
  - **Domain U (DomU):** Unprivileged guest VMs; no direct hardware access.
- Supports both **Para-Virtualization** (guest OS is modified) and **Hardware-Assisted Virtualization (HVM)**.
- *(Diagram: See Manish Sir's Virtualization.pdf, Pages 33–35)*

### 7.2 Hyper-V Architecture
- Microsoft's **Type I hypervisor** using a **microkernel architecture**.
- Installed directly on physical hardware.
- Uses **partitions** to isolate workloads:
  - **Parent partition (Root):** Runs Windows OS; has direct hardware access.
  - **Child partitions:** Run guest OS (Windows, Linux, etc.).
- VMware uses a **monolithic** architecture vs Hyper-V which uses a **microkernel** architecture.

### 7.3 CPU Virtualization Techniques

**Full Virtualization using Binary Translation:**
- Uses **binary translation** to trap sensitive instructions into VMM.
- Guest OS is **completely unaware** it is being virtualized — **no modification required**.
- VMware ESXi and Microsoft Virtual Server use full virtualization.
- Performance: typically **80–97%** of native speed.

**Para-Virtualization (OS-Assisted):**
- Guest OS is **aware it's being virtualized** — OS kernel is **modified**.
- Non-virtualizable instructions replaced with **hypercalls** that communicate directly with hypervisor.
- ✅ Better performance than binary translation.
- ❌ Cannot support unmodified OS (e.g., Windows 2000/XP).
- Example: Xen's PV mode.

**Hardware-Assisted Virtualization (HVM):**
- Microprocessor architecture has **special instructions** to aid virtualization.
- Intel VT-x / VT-i: Adds **VMX Root Mode** — traps sensitive instructions automatically.
- AMD-V: Adds **Ring -1** mode for hypervisor.
- OS can still run at Ring 0; hypervisor runs at Ring -1.
- No need for binary translation or OS modification.

### CPU Ring Levels

| Ring | Who Uses It |
|---|---|
| Ring -1 | Hypervisor (HVM) |
| Ring 0 | OS Kernel (privileged) |
| Ring 1, 2 | Rarely used |
| Ring 3 | User applications |

### 7.4 Memory Virtualization
- Traditional OS: one-stage mapping — virtual memory → machine memory.
- Virtualized: **two-stage mapping** maintained by both guest OS and VMM:
  - Virtual memory → Physical memory (guest OS)
  - Physical memory → Machine memory (VMM)
- Intel EPT (Extended Page Tables) improves performance by handling this in hardware.

### 7.5 I/O Virtualization
Three approaches to implement I/O virtualization:
1. **Full Device Emulation** — Emulates well-known real-world devices; slowest.
2. **Para-Virtualization** — Guest OS uses modified drivers to communicate with hypervisor directly.
3. **Direct I/O** — VMs access hardware directly (Intel VT-d); highest performance.

**Critical instructions categories in CPU Virtualization:**
- **Privileged instructions** — Execute only in privileged mode; trapped if executed outside.
- **Control-sensitive instructions** — Attempt to change configuration of resources.
- **Behavior-sensitive instructions** — Have different behaviors depending on resource configuration (load/store over virtual memory).

---

## 8. Scheduling in Cloud

> 📖 *Source: Manish Sir's Virtualization.pdf; Rajeev Sir's Unit-2(2).pdf*

### Critical Issues in Cloud Computing (related to scheduling)
1. **Server Consolidation** — Pack low-usage VMs onto fewer machines; free PMs switched off or used for new VMs.
2. **Hotspot Mitigation** — Detect hot/cold spots; allocate additional resources locally or via VM migration.
3. **Resource Leakage** — Resources that can't be allocated to any VM (multi-dimensional: CPU, memory, bandwidth).
4. **Load Balancing** — Distribute workload evenly.
5. **Security** — Protect multi-tenant environment.

### Fault Tolerance
**Fault Tolerance** = Capacity of a system to continue performing when one of its parts fails.

#### Reactive Fault Tolerance (After failure occurs):
| Technique | Description |
|---|---|
| **Checkpointing/Restart** | Failed task restarted from latest checkpoint, not beginning. Tools: HAProxy, Hadoop, Amazon EC2. |
| **Replication** | Multiple replicas run on different resources until success. |
| **Job Migration** | On failure, job migrated to new machine. |
| **Retry** | User resubmits task on same cloud resource. |
| **Task Resubmission** | Failed task submitted again to same or different machine. |

#### Proactive Fault Tolerance (Before failure occurs):
| Technique | Description |
|---|---|
| **Preemptive Migration** | Application monitored continuously; migrated preemptively based on feedback-loop control. |
| **Software Rejuvenation** | Periodically restart/refresh software to prevent memory leaks, resource exhaustion. |

---

## 9. Load Balancing Techniques

> 📖 *Source: Rajeev Sir's Unit-2(2).pdf — Cloud Load Balancing section*

**Load Balancing** = Process that distributes dynamic workload evenly across all nodes in the cloud, removing conditions where some nodes are overloaded and others are underloaded.

**VM Migration** is used to balance load in the cloud.

### 9.1 Static Load Balancing Algorithms
*(Decisions made based on prior knowledge, not runtime state)*

| Algorithm | Description |
|---|---|
| **Round Robin** | Assigns jobs to nodes in sequence, cyclically. Simplest method. |
| **Weighted Round Robin** | Servers with higher capacity get higher "weight" and more traffic. |
| **IP Hash** | Hash of client IP maps to a specific server. Ensures same client → same server. |
| **Min-Min** | Each task finds its minimum completion time over all machines and assigns to machine giving **minimum** completion time. Favors **short tasks** first. |
| **Max-Min** | Assigns tasks to the machine that gives the **maximum** completion time among minimums. Balances resource utilization; maximizes resource use while minimizing overload. |

### Min-Min vs Max-Min (Important!)

| Aspect | Min-Min | Max-Min |
|---|---|---|
| Task Selection | Tasks with **shortest** completion time first | Tasks with **longest** completion time first |
| Goal | Minimize overall completion time | Maximize resource utilization |
| Risk | Small tasks done fast; large tasks may wait | Large tasks started early; better balance |

### 9.2 Dynamic Load Balancing Algorithms
*(Adapt based on real-time system state)*

| Algorithm | Description |
|---|---|
| **Least Connections** | Traffic goes to server with **fewest active connections**. |
| **Least Response Time** | Directs traffic to servers with **lowest average response time** and fewest connections. |
| **Least Bandwidth** | Sends requests to server consuming **lowest bandwidth** in recent period. |

### 9.3 Other Types of Load Balancing

| Type | Description |
|---|---|
| **Centralized** | Single central load balancer controls traffic distribution across all backend servers. |
| **Distributed** | Load balancing responsibility spread across multiple nodes/layers. |
| **Power-Aware** | Balances workload AND optimizes power consumption across servers/VMs. |
| **Throttle** | Limits (throttles) rate of incoming requests to prevent server overload. |
| **Sender Initiative** | Client/load balancer decides where to send request based on predefined rules. |
| **Receiver Initiative** | Server (receiver) checks own load on arrival; may redirect if too busy. |

### 9.4 Types of Load Balancers

| Type | Description |
|---|---|
| **Network Load Balancer** | Uses IP addresses, destination ports, TCP/UDP protocols to route traffic. |
| **Application Load Balancer** | Uses URLs, SSL sessions, HTTP headers to route API traffic. |
| **Virtual Load Balancer** | Software-based (VMs, containers, or managed cloud service). Kubernetes offers this. |
| **Global Server Load Balancer** | Routes traffic to servers across multiple geographic locations; supports disaster recovery failover. |

---

## 📝 Quick Revision Summary

| Topic | Key Points |
|---|---|
| Virtualization | Abstraction layer above hardware; IBM 1960s origin |
| Type I Hypervisor | Bare metal; directly on hardware; Hyper-V, ESXi, KVM |
| Type II Hypervisor | Hosted; on top of OS; VirtualBox, VMware Workstation |
| Full Virtualization | Binary translation; guest OS unmodified; 80-97% native speed |
| Para-Virtualization | Guest OS modified; hypercalls; no Windows XP support |
| HVM | Hardware extensions (Intel VT-x/AMD-V); Ring -1 for hypervisor |
| Stop-and-Copy | Simple; VM stopped; high downtime; low total migration time |
| Pre-Copy | Live migration; iterative dirty pages; low downtime; high total time |
| Post-Copy | Resume at dest first, fetch pages on demand; no duplicate transfer |
| Min-Min | Short tasks first; minimize completion time |
| Max-Min | Long tasks first; maximize resource utilization |
| Containers | OS-level; shared kernel; Docker; lightweight vs VMs |

---

## 📚 Sources
| Content | Source |
|---|---|
| Virtualization concepts, types, hypervisors, XEN, CPU virtualization techniques | **Manish Sir** — `Virtualization.pdf` (Unit-2) |
| VM migration methods, load balancing algorithms, VM vs Containers, fault tolerance | **Rajeev Sir** — `Unit-2(1).pdf` and `Unit-2(2).pdf` |
| Additional clarifications on OS-level virtualization, library-level | **Rajeev Sir** — `Unit-2(1).pdf` |
| Min-Min, Max-Min algorithm descriptions, types of load balancers | **Rajeev Sir** — `Unit-2(2).pdf` |
| Monolithic vs Microkernel hypervisor, Fault Tolerance proactive/reactive | **Manish Sir** — `Virtualization.pdf` |
