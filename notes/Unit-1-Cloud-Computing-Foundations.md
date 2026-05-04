# Unit 1: Foundations of Cloud Computing

> **Exam Tip:** Focus on NIST definition, 5 essential characteristics, 3 service models, 4 deployment models, Cloud vs Grid vs Cluster differences, Flynn's classification, and RPC mechanism.

---

## Table of Contents
1. [History and Evolution of Cloud Computing](#1-history-and-evolution-of-cloud-computing)
2. [Definition of Cloud Computing](#2-definition-of-cloud-computing)
3. [NIST Essential Characteristics](#3-nist-essential-characteristics)
4. [Cloud Service Models](#4-cloud-service-models)
5. [Cloud Deployment Models](#5-cloud-deployment-models)
6. [Distributed Computing](#6-distributed-computing)
7. [Cluster Computing](#7-cluster-computing)
8. [Grid Computing](#8-grid-computing)
9. [Cloud vs Grid vs Cluster vs Super Computing](#9-cloud-vs-grid-vs-cluster-vs-super-computing)
10. [SOA, QoS, and SLA](#10-soa-qos-and-sla)
11. [Properties of Cloud Systems](#11-properties-of-cloud-systems)
12. [Distributed OS Concepts](#12-distributed-os-concepts)

---

## 1. History and Evolution of Cloud Computing

> 📖 *Source: Manish Sir's Cloud Computing.pdf*

### Timeline

| Era | Development |
|---|---|
| **1950s** | Mainframe computing — multiple users via dumb terminals; shared access to a central computer |
| **1960s** | IBM develops cluster computing concept; Leonard Kleinrock predicts "computer utilities" |
| **~1970** | Virtual Machines (VMs) created; VMware-like software allows multiple OS on one hardware |
| **1980s** | Cluster computing gains momentum (microprocessors + high-speed networks + scientific need) |
| **1990s** | Telecom companies offer **virtualized private network connections** (VPNs) at reduced cost |
| **1999** | **Salesforce.com** — pioneers enterprise applications delivered via the web (SaaS concept) |
| **2002** | **Amazon Web Services (AWS)** — cloud-based storage and computation services |
| **2006** | **Amazon EC2** — rent computers on demand; Grid Computing → Utility Computing |

### Evolution of Computing Paradigms (in order)
1. **Cluster Computing** — Local network of interconnected computers
2. **Grid Computing** — Solving large problems with parallel distributed computing
3. **Utility Computing** — Computing resources as a metered service
4. **SaaS** — Network-based subscriptions to applications
5. **Cloud Computing** — Anytime, anywhere access to IT resources as a service

---

## 2. Definition of Cloud Computing

> 📖 *Source: Manish Sir's Cloud Computing.pdf*

### NIST Definition (Most Important — Used in Exams)
> *"Cloud computing is a model for enabling **convenient, on-demand network access** to a **shared pool of configurable computing resources** (e.g., networks, servers, storage, applications, and services) that can be **rapidly provisioned and released with minimal management effort** or service provider interaction."*

### Buyya's Definition
> *"A Cloud is a type of parallel and distributed system consisting of a collection of interconnected and virtualised computers that are dynamically provisioned and presented as one or more unified computing resources based on service-level agreements established through negotiation between the service provider and consumers."*

### Berkeley's Definition
> Cloud computing refers to both the applications delivered as services over the Internet AND the hardware and systems software in the datacenters that provide those services. When a Cloud is made available in a pay-as-you-go manner to the public, the service being sold is **Utility Computing**.

### Simple Definition
- Cloud = Large group of interconnected computers
- Everything stored/processed in the cloud, accessed via Internet
- Pay only for what you use

---

## 3. NIST Essential Characteristics

> 📖 *Source: Manish Sir's Cloud Computing.pdf*

| # | Characteristic | Description |
|---|---|---|
| 1 | **On-demand self-service** | Provision computing capabilities automatically without human interaction with service provider |
| 2 | **Broad network access** | Capabilities available over the network; accessed via standard mechanisms (phones, tablets, laptops) |
| 3 | **Resource pooling** | Provider's resources pooled to serve multiple consumers (multi-tenant). Location independence — customer has no control/knowledge of exact resource location |
| 4 | **Rapid elasticity** | Capabilities can be elastically provisioned/released (automatically scale up/down); appears unlimited to consumer |
| 5 | **Measured service** | Resource usage monitored, controlled, and reported → pay-per-use billing |

---

## 4. Cloud Service Models

> 📖 *Source: Manish Sir's Cloud Computing.pdf + Rajeev Sir's Unit-1.pdf*

### 4.1 Infrastructure as a Service (IaaS)
- Provides **virtualized computing infrastructure** — VMs, storage, networking.
- Customer: manages OS, applications, data.
- Provider: manages hardware, hypervisor, storage, networking.
- **Examples:** Amazon EC2, Azure VMs, Google Compute Engine, Rackspace.
- **Use case:** When you need complete control over the OS and software stack.

### 4.2 Platform as a Service (PaaS)
- Provides a **platform** for developing and deploying applications — OS + middleware + runtime.
- Customer: manages applications and data.
- Provider: manages everything below (hardware, OS, middleware).
- **Examples:** Google App Engine, Microsoft Azure App Service, Heroku.
- **Use case:** Developers who want to focus on code without worrying about servers.

### 4.3 Software as a Service (SaaS)
- Provides **complete applications** over the Internet.
- Customer: just uses the application via browser.
- Provider: manages everything (infrastructure, platform, application).
- **Examples:** Gmail, Salesforce, Microsoft 365, Dropbox.
- **Use case:** End users who want ready-to-use software.

### Service Model Comparison

| Feature | IaaS | PaaS | SaaS |
|---|---|---|---|
| Customer Manages | OS, Apps, Data | Apps, Data | Nothing (just uses) |
| Provider Manages | Infra, Hypervisor | Infra + OS + Runtime | Everything |
| Flexibility | Highest | Medium | Lowest |
| Control | Most | Medium | Least |
| Examples | EC2, Azure VMs | GAE, Heroku | Gmail, Salesforce |

---

## 5. Cloud Deployment Models

> 📖 *Source: Manish Sir's Cloud Computing.pdf + Rajeev Sir's Unit-1.pdf*

### 5.1 Public Cloud
- Cloud infrastructure owned and operated by a **third-party provider**.
- Available to the **general public** over the Internet.
- Multiple tenants share same physical infrastructure.
- **Examples:** AWS, Microsoft Azure, Google Cloud Platform.
- ✅ Low upfront cost; scalable; no maintenance.
- ❌ Less control; data security concerns.

### 5.2 Private Cloud
- Cloud infrastructure operated **solely for a single organization**.
- May be on-premises or hosted by a third party.
- **Examples:** OpenStack-based private cloud, VMware Private Cloud.
- ✅ More control; better security; customizable.
- ❌ High cost; requires IT staff to maintain.

### 5.3 Hybrid Cloud
- **Combination of public and private clouds** bound by standardized technology.
- Data and applications can move between the two.
- **Example:** A company stores sensitive data in private cloud; uses public cloud for burst computing.
- ✅ Flexibility; optimized cost and security.
- ❌ Complex to manage.

### 5.4 Community Cloud
- Shared infrastructure for a **specific community** with common concerns (security, compliance, jurisdiction).
- May be managed by the community or a third party.
- **Example:** Government clouds, healthcare provider clouds.

---

## 6. Distributed Computing

> 📖 *Source: Manish Sir's Distributed Computing.pdf*

### What is Distributed Computing?
A **distributed computing system** is a network of independent computers working together to achieve common computational goals. Multiple geographically dispersed computers (nodes) collaborate to solve problems beyond individual computing capabilities.

- Large task divided into smaller subtasks → assigned to different nodes.
- Nodes process concurrently and independently → results aggregated.

### Key Components
| Component | Role |
|---|---|
| **Devices/Nodes** | Independent computers with own processing, storage, and OS |
| **Network** | Communication channel connecting all nodes; allows data exchange |
| **Resource Management** | Allocates and manages shared resources (compute, storage, network) |
| **Middleware** | Software running on nodes for communication, fault tolerance, synchronization |

### Advantages of Distributed Computing

| Advantage | Description |
|---|---|
| **Scalability** | Add new nodes instead of upgrading single machine; handles growing workloads |
| **High Availability** | Failure of one node doesn't halt the system; other nodes continue |
| **Efficiency** | Parallel processing of subtasks → significantly reduced execution time |
| **Transparency** | System appears as a single entity despite multiple nodes |

### Distributed Computing Architectures

| Architecture | Description |
|---|---|
| **Client-Server** | Clients request, servers provide. Centralized approach using TCP/IP, HTTP |
| **Three-Tier** | Presentation layer (UI) + Application layer (logic) + Data layer (database) |
| **N-Tier** | Extension of three-tier; 'n' layers each with specific function |
| **Peer-to-Peer (P2P)** | All nodes equal; each is both client and server; no central server; highly resilient |
| **Microservices** | Complex app decomposed into independent services; each performs one function |
| **Layered Model** | System organized in layers; each layer communicates with adjacent layers |

### Distributed System Models

#### 1. Physical Model
Components of physical model:
- **Nodes** — End devices (computers, servers, workstations) with own OS and middleware.
- **Links** — Communication channels (wired or wireless):
  - *Point-to-point* — connects only two nodes
  - *Broadcast* — single node transmits to multiple nodes
  - *Multi-access* — multiple nodes share same channel
- **Middleware** — Software enabling decentralized control; handles communication, fault tolerance, synchronization.
- **Network Topology** — Arrangement of nodes and links (bus, star, mesh, ring, hybrid).
- **Communication Protocols** — TCP, UDP, HTTPS, MQTT etc.

#### 2. Architectural Model
- **Client-Server**, **Peer-to-Peer**, **Layered**, **Microservices** (described above).

#### 3. Fundamental Model
- **Interaction Model** — Framework for communication patterns (Message Passing, Pub/Sub).
- **Remote Procedure Call (RPC)** — Client invokes a method on a remote server as if local.
- **Failure Model** — How failures occur and are masked.

---

## 7. Cluster Computing

> 📖 *Source: Manish Sir's Cluster Computing.pdf*

### Definition
A **cluster** is a type of parallel or distributed computer system consisting of a collection of **interconnected stand-alone computers working together as a single integrated computing resource**.

- Computers (nodes) connected through **fast Local Area Networks (LANs)**.
- Usually same hardware and OS on all nodes.
- Inspired by IBM mainframe alternative in the 1960s.
- Gained momentum in 1980s with: high-performance microprocessors + high-speed networks + HPC tools.

### Key Cluster Concepts
| Term | Meaning |
|---|---|
| **Availability** | Accessibility of a system over a period of time |
| **Resilience** | How well a system recovers from failure |
| **Fault tolerance** | Ability to continue providing service even if a component fails |
| **Reliability** | Probability that a system functions as expected |
| **Redundancy** | Duplication of critical resources to improve reliability |

### Single System Image (SSI)
- Represents the view of a distributed system as a **single unified computing resource**.
- Hides the complexities of the underlying distributed and heterogeneous nature.
- Can be established at hardware, OS, middleware, or application level.

### Resource Management System (RMS)
- Acts as **cluster middleware** implementing SSI for a cluster.
- Enables users to execute jobs without understanding cluster complexity.
- Four branches: **resource management, node monitor, job scheduling, job management**.

### Types of Cluster Computing

| Type | Description |
|---|---|
| **High Availability (HA) / Failover** | If one node fails, applications move to another node. Used for critical missions (mail, app servers). |
| **Load Balancing** | Workload distributed across multiple servers in the cluster network. |
| **High-Performance (HPC)** | Uses supercomputers and cluster computing for complex advanced computations. |

### Flynn's Classification (Cluster Programming Models)
> 📖 *Source: Manish Sir's Cluster Computing.pdf*

Flynn's taxonomy categorizes parallel computer architectures by **instructions and data streams**:

| Type | Full Form | Description | Example |
|---|---|---|---|
| **SISD** | Single Instruction, Single Data | Traditional uniprocessor; sequential; one instruction, one data stream | Traditional PC |
| **SIMD** | Single Instruction, Multiple Data | Same instruction on multiple CPUs but different data; good for vector/matrix operations | GPU, scientific computing |
| **MISD** | Multiple Instructions, Single Data | Different instructions on same dataset | `Z = sin(x)+cos(x)+tan(x)` |
| **MIMD** | Multiple Instructions, Multiple Data | Multiple instructions on multiple data; most versatile; basis for clusters | Clusters, distributed systems |

### Case Study: Google Search Engine Cluster
1. User enters query → Browser queries `www.google.com` DNS.
2. Google's DNS-based load balancer maps to nearest cluster.
3. Hardware load balancer distributes request to Google Web Server (GWS).
4. GWS coordinates: index servers consult inverted index → relevance scores.
5. Document servers fetch title and keyword-in-context.
6. Spell checker + ad server activated → result returned.

**Google Design Factors:** Reliability + Request throughput. Uses 15,000+ commodity PCs distributed worldwide.

### Cluster Advantages
- Low-entry costs for supercomputing-level performance
- Incrementally upgradeable
- Open source development platforms
- Vendor independence

### LINDA and JavaSpaces (Cluster Programming Examples)
- **LINDA:** Uses tuple-space (shared distributed memory) for parallel coordination. Tuples written/read/deleted from shared memory.
- **JavaSpaces:** Object-oriented Linda; supports mobile code (not just data, but also code moves between nodes); optional transactional access.

---

## 8. Grid Computing

> 📖 *Source: Manish Sir's Grid Computing.pdf*

### Definition
**Grid computing** is a form of distributed computing whereby a *"super and virtual computer"* is composed of a cluster of **networked, loosely coupled computers** acting in concert to perform very large tasks.

- Decentralized: every node manages its own resources independently.
- Combines computer resources spread over **different geographical locations**.
- All unused resources on multiple computers pooled for a single task.
- Enables **virtual organizations** to share geographically distributed resources.

> *"A computational grid is a hardware and software infrastructure that provides dependable, consistent, and inexpensive access to high-end computational capabilities."*

### Grid Criteria (Must satisfy all 3)
1. Coordinates resources that are **NOT subject to centralized control**.
2. Uses **standard, open, general-purpose protocols and interfaces**.
3. Delivers **non-trivial qualities of service** (reliability, performance, scalability, security).

### Grid Topologies

| Topology | Description |
|---|---|
| **Intragrid** | Local grid within an organization; trust based on personal contracts |
| **Extragrid** | Resources of a consortium of organizations via VPN; trust on B2B contracts |
| **Intergrid** | Global sharing through the Internet; trust via certification organizations |

### Types/Methods of Grid Computing

| Method | Description |
|---|---|
| **Distributed Supercomputing** | Combine multiple high-capacity resources into a virtual supercomputer; tackle problems unsolvable on a single system |
| **High-Throughput Computing** | Schedule large numbers of loosely coupled tasks; put unused processor cycles to work |
| **On-Demand Computing** | Use grid to meet short-term resource requirements not locally available |
| **Data-Intensive Computing** | Synthesize new information from data in distributed repositories and digital libraries; data mining |
| **Collaborative Computing** | Enable human-to-human interactions; virtual shared spaces |
| **Logistical Networking** | Expose storage resources inside networks; optimize global scheduling of data transport and storage |

### Computational Grid vs Data Grid

| Feature | Computational Grid | Data Grid |
|---|---|---|
| **Focus** | Distributing computational tasks | Managing and distributing large amounts of data |
| **Function** | Parallel processing of tasks | Sharing and accessing distributed data |
| **Key Features** | Parallel processing, load balancing | Data replication, caching, distributed access |
| **Example** | MapReduce | BIRN (Biomedical), SCEC (Earthquake Center) |

### Layered Grid Architecture
| Layer | Function |
|---|---|
| **Fabric** | Access to shared resources (computers, storage, datasets, programs, networks) |
| **Connectivity** | Core protocols for Grid-specific network transactions; security (authentication, authorization) |
| **Resource** | Protocols to initiate and control sharing of local resources (GRIS, gatekeeper) |
| **Collective** | System-oriented capabilities wide-scale in deployment (GIIS, bandwidth brokers, resource brokers) |
| **Application** | Application-specific protocols and services |

### Grid Middleware Examples
| Middleware | Origin | Specialty |
|---|---|---|
| **Globus** | Chicago Univ | Comprehensive Grid toolkit |
| **Condor** | Wisconsin Univ | High-throughput computing |
| **Legion** | Virginia Univ | Virtual workspaces/collaborative computing |
| **IBP** | Tennessee Univ | Logistical networking |
| **NetSolve** | — | Scientific problems in heterogeneous environments |

### OGSA and OGSI

**OGSA (Open Grid Services Architecture):**
- Standard and open architecture for Grid systems.
- Based on Grid computing + Web Services concepts.
- Defines core set of standard service interfaces (state management, fault management, service creation/management).
- Service-Oriented Architecture (SOA) principles — services can be combined for complex applications.

**OGSI (Open Grid Services Infrastructure):**
- Provides the **infrastructure layer** for OGSA.
- Based on web services (SOAP, WSDL).
- Built on WSRF (Web Services Resources Framework).
- Analogy: OGSA = architect's blueprint; OGSI = engineer's structural design.

### GridSim Simulation Toolkit
- Java-based toolkit for modeling and simulation of distributed resource management and scheduling.
- Based on **SimJava** (discrete-event simulation).
- All components communicate through **message passing**.
- Supports: heterogeneous resources, space/time sharing, advance reservation, market-driven economic models.

### Grid Environment Flow
1. User sends computation/data-intensive application.
2. **Grid Information Service** — collects details of available Grid resources.
3. **Resource Broker** — distributes jobs based on QoS requirements.
4. **Grid Resources** (clusters, PCs, supercomputers, databases) — execute jobs.
5. Results returned to user.

---

## 9. Cloud vs Grid vs Cluster vs Super Computing

> 📖 *Source: Manish Sir's Cloud Computing.pdf*

| Feature | Super Computing | Cluster Computing | Grid Computing | Cloud Computing |
|---|---|---|---|---|
| **Definition** | One powerful computer with specialized resources | Network of servers (same hardware/OS) via LAN | Heterogeneous computers across organizations via internet | On-demand virtualized resources delivered as a service |
| **Scope** | Single machine | Local Area Network (LAN) | Wide Area / Internet | Internet |
| **Resource Ownership** | Single org | Single org | Multiple orgs (shared) | Third-party provider |
| **Virtualization** | No | No | Partial | Yes (core technology) |
| **Scalability** | Limited (hardware upgrade) | Add nodes manually | Complex, less dynamic | Highly elastic (automated) |
| **Purpose** | Single complex task | Parallel processing, HPC | Research, scientific computing | General-purpose, on-demand |
| **Orientation** | Task-specific | Application | Application | Service |
| **Pricing** | Buy hardware | Buy hardware | Free/shared | Pay-per-use |

---

## 10. SOA, QoS, and SLA

> 📖 *Source: Manish Sir's Cloud Computing.pdf*

### Service Oriented Architecture (SOA)
SOA is a collection of **services that communicate with each other**:
- Services independently developed, deployed, and operated.
- **Loose coupling** — changes to one service don't impact others.
- **Interoperability** — services communicate across different technologies.
- Usually implemented via **Web Service model** (SOAP, WSDL, REST).

### What is a Service?
- A self-contained unit of functionality accessible by other software components.
- Properties:
  - **Well-defined** — clear interface
  - **Self-contained** — no external dependencies
  - **Stateless** — does not depend on context/state of other services

### Web Services
- Standardized way for different software applications to communicate over the web.
- **WSDL (Web Services Description Language)** — XML-based interface description.
- Four operations: One-way, Request-Response, Solicit-Response, Notification.

### Quality of Service (QoS)
The ability of a cloud service provider to deliver **reliable and predictable performance** to users.

| QoS Dimension | Key Metrics |
|---|---|
| **Performance** | Response time, throughput |
| **Availability** | Uptime percentage (e.g., "Five Nines" = 99.999%) |
| **Reliability** | Fault tolerance, failover mechanisms |
| **Scalability** | Elasticity — scale up/down automatically |
| **Network Performance** | Bandwidth, latency |
| **Security** | Data protection, compliance |
| **Resource Management** | Fair and efficient resource allocation |

### Service Level Agreement (SLA)
> *"A SLA is a contract between a network service provider and a customer that specifies, usually in measurable terms (QoS), what services the network service provider will furnish."*

**Common SLA content:**
- Performance guarantee metrics
- Up-time and down-time ratio
- System throughput
- Response time
- Problem management details
- **Penalties for non-performance**
- Documented security capabilities

---

## 11. Properties of Cloud Systems

> 📖 *Source: Manish Sir's Cloud Computing.pdf*

### Scalability and Elasticity
- **Scalability** — Ability to handle growing amounts of work gracefully OR be readily enlarged.
- **Elasticity** — Ability to quantifiably adapt resource allocation in real-time based on demand.
- Achieved via:
  - **Dynamic Provisioning** — Automatic allocation/scaling of resources based on demand.
  - **Multi-tenant Design** — Single software instance serves multiple organizations with virtual partitioning.

### Availability and Reliability
- **Availability** — Degree to which system is in operable state when needed. "Five Nines" = 99.999%.
- **Reliability** — Ability to perform required functions under stated conditions for a specified period.
- Achieved via:
  - **Fault Tolerance** — System continues despite component failure. Four characteristics:
    1. No single point of failure
    2. Fault detection and isolation
    3. Fault containment (prevent propagation)
    4. Availability of reversion modes
  - **System Resilience** — Ability to return to original state after failure.

### Disaster Recovery Strategies
- **Backup** — Regular data backups at off-site location.
- **Replication** — Replicate data or whole system to off-site location.
- **Local mirroring** — Mirror systems locally.
- **Surge protector** + **UPS (Uninterruptible Power Supply)**.

---

## 12. Distributed OS Concepts

> 📖 *Source: Manish Sir's Distributed Computing.pdf*

### Distributed Operating System
A Distributed OS connects several computer systems through a single communication channel. Each system has **individual processors and memory**; they communicate through **high-speed buses or telephone lines**.

**Design Issues:**
1. **Transparency** — System appears as a single entity to users.
2. **Flexibility** — Ease of modification; microkernel vs monolithic kernel.
3. **Reliability** — Fault tolerance, availability, security.
4. **Performance** — Speed comparable to single-processor systems.
5. **Scalability** — Handle much larger systems without bottlenecks.

### Types of Transparency in Distributed Systems

| Type | Description | Example |
|---|---|---|
| **Location** | Access resources without knowing physical location | DNS, VMs |
| **Access** | Access resources uniformly regardless of distribution | RPC |
| **Concurrency** | Hide complexities of concurrent access | Locking, transactions |
| **Replication** | Multiple replicas appear as one resource | CDNs |
| **Failure** | Failures don't disrupt service availability | Load balancers, heartbeating |
| **Performance** | Consistent performance despite hardware variations | Load balancing |
| **Security** | Security integrated seamlessly; data and resources protected | Encryption, access control |
| **Management** | Simplified monitoring and control of distributed resources | Cloud Management Platforms |

### Remote Procedure Call (RPC)

> 📖 *Source: Manish Sir's Distributed Computing.pdf*

**RPC** allows a program to execute a procedure on a **remote server** as if it were a **local procedure call**.

#### RPC Components:
- **Client Stub** — Local proxy; marshals (packs) arguments for transmission.
- **Server Stub** — Receives request; unmarshals (unpacks) arguments; invokes actual procedure; marshals result.
- **Marshalling** — Converting arguments into byte stream for network transmission.
- **Unmarshalling** — Converting received byte stream back to original data format.
- **Transport Protocol** — TCP or UDP for data transmission.

#### Steps in Making an RPC:
1. Client calls **client stub** in normal way.
2. Client stub builds a message → traps to kernel.
3. Kernel sends message to **remote kernel**.
4. Remote kernel passes message to **server stub**.
5. Server stub unpacks parameters → calls **server procedure**.
6. Server computes results → returns to server stub.
7. Server stub packs results → traps to kernel.
8. Remote kernel sends message to **client kernel**.
9. Client kernel gives message to **client stub**.
10. Client stub unpacks results → returns to **client**.

### Message Passing in Distributed Systems
- Communication between nodes via **data packets**.
- Data packet = **Fixed-length header** (sender/receiver address, message ID, data type, byte count) + **Variable-length data block**.
- Acknowledgement sent after successful receipt.

#### IPC Challenges:
1. **Naming and Name Resolution** — Each process has unique Process-ID; naming system resolves conflicts.
2. **Routing Strategies** — How data packet travels from sender to receiver; must be efficient, secure, optimal.
3. **Connection Strategies** — Circuit Switching / Message Switching / **Packet Switching**.

### Synchronization Types

| Type | Description |
|---|---|
| **Blocking (Synchronous)** | Sender remains blocked until receiver acknowledges. Timeout prevents deadlock. |
| **Non-Blocking (Asynchronous)** | Sender continues work after placing message in buffer. Receiver checks via **Polling** or **Interrupt** method. |

### Buffering Types

| Type | Description |
|---|---|
| **Null Buffering** | No buffer; sender suspended until receiver ready. |
| **Single Message Buffering** | Single buffer at receiver; message available when receiver ready. |
| **Multiple Message Buffering** | Mailbox-style buffer; multiple messages stored; receiver retrieves when ready. |

---

## 📝 Quick Revision Summary

| Topic | Key Points |
|---|---|
| NIST Characteristics | On-demand, Broad access, Resource pooling, Rapid elasticity, Measured service |
| Service Models | IaaS (VMs) → PaaS (Platform) → SaaS (Software) |
| Deployment Models | Public, Private, Hybrid, Community |
| Cluster Computing | Stand-alone computers via LAN; SSI; HA, Load Balancing, HPC |
| Flynn's Classification | SISD (sequential), SIMD (vector), MISD (rare), MIMD (clusters) |
| Grid Computing | Loosely coupled; decentralized; virtual organizations; OGSA/OGSI |
| Grid Layers | Fabric → Connectivity → Resource → Collective → Application |
| Grid Methods | Distributed Supercomputing, High-Throughput, On-Demand, Data-Intensive, Collaborative, Logistical |
| Cloud vs Grid | Cloud = service-oriented; Grid = application-oriented; Cloud uses virtualization |
| SOA | Loose coupling; interoperability; services via Web Services (SOAP, WSDL) |
| SLA | Contract with performance metrics, uptime, throughput, penalties |
| QoS | Response time, throughput, availability (Five Nines = 99.999%), reliability |
| RPC | Client stub → marshalling → transport → server stub → unmarshalling → execute → return |
| Transparency Types | Location, Access, Concurrency, Replication, Failure, Performance, Security, Management |
| Fault Tolerance | No SPOF, fault detection, fault containment, reversion modes |

---

## 📚 Sources

| Content | Source |
|---|---|
| History, NIST definition, service models, deployment models, Cloud vs Grid/Cluster, SOA, QoS, SLA, scalability/elasticity, fault tolerance | **Manish Sir** — `Cloud Computing.pdf` |
| Distributed computing architecture, physical/architectural/fundamental models, RPC, message passing, synchronization, buffering, transparency types, Distributed OS design | **Manish Sir** — `Distributed Computing.pdf` |
| Cluster computing definition, SSI, RMS, Flynn's classification, LINDA, JavaSpaces, cluster types, Google case study | **Manish Sir** — `Cluster Computing.pdf` |
| Grid computing definition, OGSA/OGSI, GridSim, layered architecture, methods of grid computing, grid middleware | **Manish Sir** — `Grid Computing.pdf` |
| Additional cloud concepts, deployment models, Unit 1 overview | **Rajeev Sir** — `Unit-1(1).pdf`, `Unit-1(2).pdf` |
