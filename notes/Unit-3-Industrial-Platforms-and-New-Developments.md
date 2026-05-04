# Unit 3: Industrial Platforms and New Developments

> **Exam Tip:** Focus on Amazon EC2/S3, Google App Engine key features, OpenStack components (Nova, Neutron, Keystone, Cinder, Swift, Glance, Horizon), HDFS architecture, MapReduce flow, CloudSim architecture, and Aneka platform features.

---

## Table of Contents
1. [Cloud Storage Types](#1-cloud-storage-types)
2. [Amazon EC2 and S3](#2-amazon-ec2-and-s3)
3. [Google App Engine (GAE)](#3-google-app-engine-gae)
4. [Microsoft Azure](#4-microsoft-azure)
5. [Building Private/Hybrid Cloud — OpenStack](#5-building-privatehybrid-cloud--openstack)
6. [Eucalyptus (Open-Source Private Cloud)](#6-eucalyptus-open-source-private-cloud)
7. [MapReduce and HDFS](#7-mapreduce-and-hdfs)
8. [CloudSim](#8-cloudsim)
9. [Aneka Platform](#9-aneka-platform)

---

## 1. Cloud Storage Types

> 📖 *Source: Manish Sir's Unit-3.pdf + Rajeev Sir's Unit-3.pdf*

### 1.1 Block Storage
- Works by dividing data into **fixed-sized blocks** stored as individual units.
- OS gives each block a unique address using **Logical Block Addressing (LBA)**.
- Allows **direct access** to individual blocks — read/write without retrieving entire dataset.
- Can only be accessed **within the same AWS region** (through instance).
- **Example:** AWS EBS (Elastic Block Store)
- **Best for:** Databases, VMs, transactional applications.

### 1.2 Object Storage
- Stores data as **discrete units called objects** (actual data + metadata).
- Metadata includes: unique identifier, object name, size, creation date, custom tags.
- A **hashing algorithm** generates global ID from object content (same content = same ID).
- Object storage **cannot be mounted**.
- Can be **accessed globally through the internet**.
- **Example:** AWS S3 (Simple Storage Service), Dropbox; Netflix stores all video content in S3.
- **Best for:** Backup, media storage, big data.

### 1.3 File Storage
- **Hierarchical folder structure** (like a local filesystem), accessed over NFS or SMB.
- Multiple VMs can **mount the same share simultaneously** and read/write concurrently.
- Security managed via **user and group permissions**.
- **Example:** AWS EFS (Elastic File System), Google Filestore
- **Best for:** Shared file systems, collaboration.

### Storage Comparison Table

| Feature | Block Storage | Object Storage | File Storage |
|---|---|---|---|
| Data Structure | Blocks | Objects with metadata | Files & Folders |
| Access Method | Mounted like a disk | API-based | NFS/SMB protocol |
| Performance | High (low-latency) | Moderate | Moderate |
| Scalability | Limited | Highly Scalable | Moderate |
| Best For | Databases, VMs | Backup, Big Data, Media | Shared FS, Collaboration |
| AWS Example | EBS | S3 | EFS |
| Mountable? | Yes | **No** | Yes |
| Internet Access | No (region-bound) | Yes (globally) | Network-based |

---

## 2. Amazon EC2 and S3

> 📖 *Source: Rajeev Sir's Unit-3.pdf + Manish Sir's Market-oriented Cloud Computing.pdf*

### Amazon EC2 (Elastic Compute Cloud)
- Provides a **virtual computing environment** for running Linux-based (and Windows) applications.
- A user creates or selects an **Amazon Machine Image (AMI)** containing applications, libraries, data, and configuration.
- AMIs are uploaded to **Amazon S3** before instances can be started.
- EC2 charges the user for the **time when the instance is alive**.
- **AWS operates 33+ geographic regions** worldwide.
- Each region has **Availability Zones (AZs)** — physically separate data centers for fault tolerance.
- Supports: Public Cloud, Hybrid Cloud, and Private Cloud deployment models.

### Key AWS Services

| Category | Services |
|---|---|
| Compute | EC2 (VMs), Lambda (serverless), ECS/EKS (containers), Elastic Beanstalk (PaaS) |
| Storage | S3 (object), EBS (block), EFS (file), Glacier (archive) |
| Databases | RDS (relational), DynamoDB (NoSQL), Aurora, ElastiCache (cache) |
| Networking | VPC, Route 53 (DNS), CloudFront (CDN), ELB (load balancer) |
| Security | IAM, KMS, Shield (DDoS), GuardDuty, WAF |
| Monitoring | CloudWatch (metrics), CloudTrail (audit log), X-Ray (tracing) |

### Amazon S3 (Simple Storage Service)
- Amazon S3 charges for **data transfer** (upload and download).
- Stores VM images, AMIs, application data globally.
- Used as the backbone of AWS object storage — accessible from anywhere.

---

## 3. Google App Engine (GAE)

> 📖 *Source: Manish Sir's Unit-3.pdf + Rajeev Sir's Unit-3.pdf*

**Google App Engine** is a cloud computing **Platform as a Service (PaaS)** for developing and hosting web applications in Google-managed data centers.

- GAE is Google's **fully managed and serverless** application development platform.
- Developers focus on code; Google handles scaling, load balancing, and server management.

### Two Environments
| Environment | Description |
|---|---|
| **Standard** | Sandboxed, constrained; fast cold start; scales to zero |
| **Flexible** | Custom Docker containers; more control; minimum 1 instance always |

### GAE Architecture Components

> 📖 *Source: Manish Sir's Unit-3.pdf*

| Component | Role |
|---|---|
| **Frontend** | Receives incoming user requests and routes to appropriate service |
| **Load Balancer** | Distributes incoming traffic among multiple instances |
| **Application Server** | Runs the application code; connects to various backends |
| **Datastore** | NoSQL datastore for app data |
| **Memcache** | In-memory caching for performance improvement |
| **Task Queue** | Queues background tasks for asynchronous execution |
| **Cloud SQL** | Managed MySQL/PostgreSQL database |
| **Cloud Storage** | Stores and retrieves large amounts of data (files, images) |
| **Cloud IAM** | Manages access control to App Engine resources |
| **Cloud Monitoring** | Collects, analyzes, and alerts on performance data |

### GAE Deployment Flow (Step-by-Step)
> 📖 *Source: Rajeev Sir's Unit-3.pdf*

1. **Developer** writes code → runs `gcloud app deploy`
2. **Cloud Build** — builds, packages into container image
3. **IAM** — verifies deployment permissions
4. **Artifact Registry** — stores the container image
5. **App Engine Runtime** — runs app inside auto-managed container
6. **Cloud Storage** — serves static files (HTML, CSS, JS)
7. **Cloud SQL** — connects app to managed database via secure proxy
8. **Autoscaler** — adds/removes instances based on traffic demand
9. **Memorystore** — Redis cache for sessions and frequently read data
10. **Cloud Load Balancer** — routes all incoming HTTPS traffic
11. **User/Client** — receives response; unaware of instance count
12. **Cloud Monitoring & Logging** — all logs/metrics stream automatically

### Key Features of GAE

1. **Managed Infrastructure** — Google handles scaling, load balancing, server management.
2. **Scalability** — Automatically scales based on demand; no manual intervention.
3. **Supported Languages** — Python, Java, Node.js, Go, PHP.
4. **Data Storage** — Google Cloud Datastore (NoSQL) + Cloud SQL (relational).
5. **Integrated Services** — Seamlessly integrates with Cloud Storage, Pub/Sub, Bigtable.
6. **Development Tools** — Google Cloud SDK (CLI) + Cloud Console (web UI).
7. **Security & Compliance** — HTTPS support, IAM, Google's robust network infrastructure.
8. **Cost Management** — Pay only for resources used; free tier available.

### Why GAE?
- Lower cost of ownership
- Rich set of APIs
- Fully featured SDK for local development
- Easy deployment

---

## 4. Microsoft Azure

> 📖 *Source: Manish Sir's Unit-3.pdf + Rajeev Sir's Unit-3.pdf*

**Microsoft Azure** (formerly Windows Azure) is Microsoft's **public cloud computing platform** providing compute, analytics, storage, and networking services.

### Azure Key Highlights
- Customers access all services through the **Azure portal**.
- Offers **IaaS, PaaS, and SaaS** models.
- Used for: VMs, databases, backup, disaster recovery.
- Provides **Trust Center** — security, privacy, and compliance information.

### Windows Azure Architecture Layers

> 📖 *Source: Rajeev Sir's Unit-3.pdf*

| Layer | Component | Role |
|---|---|---|
| 1 | **ARM (Azure Resource Manager)** | Single entry point for all Azure operations; dispatches every request |
| 2 | **Entra ID (Azure AD)** | Token authentication + RBAC; verifies identity and permissions |
| 3 | **Networking** | Front Door, Load Balancer, VNet routing; WAF + DDoS protection at edge |
| 4 | **Core Services** | Actual Azure service (VM = IaaS, App Service = PaaS, SaaS products) |
| 5 | **Virtualization** | Hypervisor carves physical hardware into isolated VMs/containers per tenant |
| 6 | **Physical Data Centers** | Bare-metal servers, storage arrays in 60+ global regions |

### Azure Customer Support Plans

| Plan | Cost |
|---|---|
| Basic | Free (all accounts) |
| Developer | $29/month |
| Standard | $100/month |
| Professional Direct | $1,000/month |
| Enterprise (Premier) | Not disclosed |

### AWS vs Azure vs Google Cloud Comparison

| Feature | AWS | Azure | Google Cloud |
|---|---|---|---|
| Market Share | 33% (largest) | 22% | 9% |
| Regions | 33+ | 54+ | 21+ |
| Pricing | Costly | Manageable | Cheapest |
| Free Trial | 1 year | $200/1 year | $300/1 year |
| Big Data & Analytics | Medium | Most powerful | Leader |
| Storage | Largest range (S3) | Medium-large | Basic/medium |
| IoT | Larger provider | Limited | Needs improvement |

---

## 5. Building Private/Hybrid Cloud — OpenStack

> 📖 *Source: Rajeev Sir's Unit-3.pdf + Manish Sir's Unit-3.pdf + Manish Sir's Open-stack-PPT.pdf*

**OpenStack** is an open-source cloud platform originally developed by **NASA** (computing) and **Rackspace** (storage) in **2010**.

- Used to build and manage **both private and public clouds**.
- It is a **control layer** situated above virtualized layers.
- Manages resources regardless of virtualization technology used (VMware ESX/ESXi, KVM, Xen, etc.).
- OpenStack source code is open — can be modified as per user needs.

### OpenStack Deployment Models
1. **OpenStack-based public cloud** — Vendor provides public cloud based on OpenStack.
2. **On-premise distribution** — Clients download and install within their own network.
3. **Hosted OpenStack private cloud** — Vendor hosts the hardware and software.
4. **OpenStack-as-a-Service** — Vendor hosts OpenStack management Software as a Service.

### OpenStack Core Components

> 📖 *Source: Rajeev Sir's Unit-3.pdf — OpenStack Components section*

| # | Component | Name | Function |
|---|---|---|---|
| 1 | **Nova** | Compute | Handles VM lifecycle: creation, resource allocation, policy management. Schedules VMs on compute nodes. |
| 2 | **Neutron** (Quantum) | Networking | API-driven; manages network activity. Assigns dedicated/floating IPs; diverts traffic during VM failure. |
| 3 | **Keystone** | Identity | User authentication and RBAC for all OpenStack components. Central authentication service. |
| 4 | **Cinder** | Block Storage | Provides persistent block storage to running VM instances. Supports volume snapshots. |
| 5 | **Swift** | Object Storage | Equivalent to AWS S3. Distributed storage for static data (VM snapshots, photos, backups). Auto-replicates across nodes. |
| 6 | **Glance** | Image Service | Stores VM images and snapshots used as templates for new VMs. |
| 7 | **Horizon** | Dashboard | Web-based GUI for managing VMs, networks, volumes. All hypervisors become a single resource pool. |
| 8 | **Ceilometer** | Telemetry | Tracks resource usage and generates billing data. |
| 9 | **Heat** | Orchestration | Automates cloud infrastructure; auto-scales resources using pre-defined templates. |

### How OpenStack Works (Step-by-Step)

1. **User authenticates** via Horizon, CLI, or API → **Keystone** provides auth token.
2. **VM requested** → **Nova** schedules VM on available compute node → boots from **Glance** image.
3. **Networking** → **Neutron** assigns IP, creates virtual switch, ensures connectivity.
4. **Storage:**
   - Block storage: **Cinder** attaches a volume to VM.
   - Object storage: **Swift** for large unstructured data via HTTP API.
5. **Monitoring/Management** → **Horizon** or APIs; **Ceilometer** tracks usage for billing.
6. **Auto-Scaling** → **Heat** automatically provisions new instances when demand increases.

### OpenStack vs Eucalyptus

| Feature | OpenStack | Eucalyptus |
|---|---|---|
| AWS Compatibility | No | Yes |
| Open-Source | Yes | Yes |
| Multi-Hypervisor Support | Yes (KVM, LXC, VMware) | Yes (KVM, Xen, VMware) |
| Best For | Large Private Clouds | AWS Hybrid Cloud |

---

## 6. Eucalyptus (Open-Source Private Cloud)

> 📖 *Source: Rajeev Sir's Unit-3.pdf + Manish Sir's Unit-3.pdf*

**Eucalyptus** (Elastic Utility Computing Architecture for Linking Your Programs to Useful Systems) is an open-source software platform for private cloud environments.

- Provides **IaaS model** — virtualized compute, storage, and networking.
- Supports **AWS-compatible APIs** — easy integration with public clouds.
- Can be deployed without modification on Ubuntu, RHEL/CentOS, openSUSE, Debian.
- Was developed to support **High Performance Computing (HPC)**.

### Eucalyptus Components

| Component | Role |
|---|---|
| **Cloud Controller (CLC)** | Frontend of entire ecosystem; provides EC2/S3-compatible web services interface; manages authentication and resource scheduling |
| **Cluster Controller (CC)** | Manages one or more Node Controllers; deploys and manages instances; handles networking for running instances |
| **Node Controller (NC)** | Runs on physical machines; manages VM lifecycle (start, stop, migrate) |
| **Walrus Storage Controller** | Simple file storage (like AWS S3); stores machine images, snapshots, and files |
| **Storage Controller (SC)** | Manages persistent block storage (like AWS EBS) |

### How Eucalyptus Works
1. User requests a VM via AWS-compatible APIs.
2. **CLC** decides where to run the VM.
3. **CC** selects appropriate Node Controller.
4. **NC** launches the VM using KVM or Xen.
5. Storage and networking configured via Walrus and SC.
6. User accesses the VM instance.

---

## 7. MapReduce and HDFS

> 📖 *Source: Manish Sir's Unit-3.pdf + Rajeev Sir's Unit-3.pdf*

### Why MapReduce?
- Classical data processing: single machine can't handle 10 billion web pages (≈200 TB at 50 MB/s = 46+ days).
- **Solution:** Distributed data processing across a cluster of computers.
  1. Split data into small chunks
  2. Send different chunks to different machines
  3. Collect results from different machines

### Challenges in Distributed Computing
| Challenge | Problem |
|---|---|
| **Node failures** | 1000 servers → 1 failure/day; 1M servers → 1000 failures/day → data loss, restart needed |
| **Network bottleneck** | 1 Gbps bandwidth; moving 10 TB takes 1 day |
| **Distributed programming complexity** | Data distribution non-trivial; race conditions; ordering constraints |

### MapReduce Solution
> 📖 *Source: Rajeev Sir's Unit-3.pdf — "Introduced by Google in 2004"*

**MapReduce** is a programming model for processing large datasets in parallel across a distributed cluster. Introduced by **Google in 2004**.

#### How MapReduce Addresses Challenges:
1. **Data loss prevention** — Multiple copies of data in different machines.
2. **Data movement minimization** — Move computation TO the data (not vice versa).
3. **Simple programming model** — Only two functions: **Map** and **Reduce**.

### MapReduce Flow

```
Input Data
    ↓
Map Function (reads input → emits intermediate key-value pairs)
    ↓
Shuffle & Sort (groups values by key)
    ↓
Reduce Function (aggregates values for each key)
    ↓
Output stored on HDFS
```

- **Map Function:** Reads raw input records; transforms each into intermediate **key-value pairs**. Does NOT aggregate — just labels and emits.
- **Reduce Function:** Receives all values grouped under the same key (after shuffle); aggregates into final result.

### Word Count Example
- Input: "Hello World Hello"
- Map: `(Hello,1), (World,1), (Hello,1)`
- Shuffle: `Hello:[1,1], World:[1]`
- Reduce: `Hello:2, World:1`

### Advantages of MapReduce
1. **Parallel processing** — tasks run simultaneously across nodes
2. **Data locality** — processing moves to where data is stored (cheaper than moving data)

### HDFS (Hadoop Distributed File System)

> 📖 *Source: Rajeev Sir's Unit-3.pdf + Manish Sir's Unit-3.pdf*

**HDFS** is a distributed file system that handles large datasets running on commodity hardware. It's one of the major components of Apache Hadoop (others: MapReduce, YARN).

#### HDFS Architecture
- **NameNode (Master):** Stores metadata — file names, block locations, permissions.
- **DataNodes (Workers):** Store actual data in the form of blocks.
- File split into **contiguous chunks (16–64 MB each)**.
- Each chunk **replicated 2–3 times** on different machines (different racks preferred).

#### DFS Summary
| Component | Role |
|---|---|
| NameNode | Metadata storage (file names, block locations) |
| DataNode | Actual data storage in blocks |
| Block size | 16–64 MB per chunk |
| Replication | 2–3 copies per block, on different nodes |

### Hadoop Ecosystem
- **YARN** (Yet Another Resource Negotiator) — Resource management and job scheduling layer; decides which job gets resources and where tasks run.
- **MapReduce** — Processing component (heart of Hadoop).
- **HDFS** — Storage component.
- **Apache Pig** — High-level data processing tool to simplify big data work.
- **Apache Hive** — Data warehouse tool for querying large datasets (SQL-like).
- **Apache HBase** — NoSQL database built on top of HDFS.

### Big Data and Cloud Computing — 5 Vs

| V | Meaning |
|---|---|
| **Volume** | Amount of data |
| **Variety** | Different types (structured, semi, unstructured) |
| **Velocity** | Speed of data processing and analysis |
| **Value** | Deriving meaningful insights |
| **Veracity** | Quality and reliability of data |

---

## 8. CloudSim

> 📖 *Source: Manish Sir's Unit-3.pdf + Rajeev Sir's Unit-3.pdf*

**CloudSim** is an open-source framework for **modeling and simulation** of cloud computing infrastructures and services.

- Developed under guidance of **Dr. Raj Kumar Buyya** at **CLOUDS Laboratory, University of Melbourne**.
- Allows researchers/developers to test cloud application performance in a **controlled environment** without actual deployment.

### CloudSim Architecture

| Component | Description |
|---|---|
| **CloudSim Core** | Foundational infrastructure; models data centers, hosts, VMs, and cloudlets |
| **Extensions & Modules** | Modular, extensible design — add custom functionality |
| **Cloudlet** | Models a task/job (attributes: instruction length, I/O file size, processors required) |
| **CloudletScheduler** | Implements policies for sharing processing power among cloudlets in a VM — Space-Shared (`CloudletSchedulerSpaceShared`) or Time-Shared (`CloudletSchedulerTimeShared`) |
| **Datacenter** | Models core infrastructure (hardware) offered by cloud providers (Amazon, Azure, GAE) |
| **DatacenterBroker** | Mediates negotiations between SaaS providers and Cloud providers |

### How CloudSim Works
- `Datacenter.java` — simulates regions and data centers
- `Cloudlet.java` — simulates cloud workloads
- `DatacenterBroker.java`, `CloudletScheduler.java`, `VmAllocationPolicy.java` — simulate load balancing and policy implementation
- Uses **discrete event simulation engine** to keep track of task assignments among simulated cloud components

### CloudSim Key Features

| Feature | Description |
|---|---|
| **Infrastructure Modeling** | Models data centers, VMs, hosts, network elements; custom data center configurations |
| **Workload Generation** | Generates synthetic workloads with arrival rates, task sizes, resource requirements |
| **Resource Management** | Supports various allocation/scheduling policies; task scheduling, VM placement, load balancing |
| **Energy-Aware Simulation** | Models energy consumption; evaluates dynamic VM consolidation and scheduling |
| **Networking Simulation** | Models network latency, bandwidth constraints and their impact on performance |
| **Visualization & Analysis** | Generates graphs for resource utilization, response time, energy consumption |
| **Extension & Customization** | Designed to be extensible for custom research scenarios |

---

## 9. Aneka Platform

> 📖 *Source: Manish Sir's Unit-3.pdf + Rajeev Sir's Unit-3.pdf*

**Aneka** is a **Platform as a Service (PaaS)** developed by **Manjrasoft**, designed to support development and deployment of cloud applications in distributed computing environments.

- Developed by **CLOUDS Laboratory, University of Melbourne**.
- Uses **unused CPU cycles** of a heterogeneous network of desktop PCs, servers, or data centers.
- Provides developers with a rich set of **APIs** for transparently exploiting distributed resources.
- Runs on **private, public, or hybrid clouds**.
- Integrates with: **Amazon EC2, Microsoft Azure, GoGrid**.

### Aneka Cloud Architecture

> 📖 *Source: Manish Sir's Unit-3.pdf — Aneka Cloud Architecture section (page 394)*

#### Layer 1: Resource Layer
- **Physical Resources:** Actual computing hardware — servers, clusters, data centers.
- **Virtualization:** Supports hypervisors and containers for virtualized environments; enables isolation and efficient utilization.

#### Layer 2: Middleware Layer
- **Aneka Runtime Environment:** Core infrastructure for executing and managing cloud applications; includes task scheduling, resource management, and component communication.
- **Task Execution Engine:** Executes cloud application tasks; handles task submission, monitoring, coordination across distributed nodes.
- **Communication Infrastructure:** Protocols and middleware for seamless interaction between components on different nodes.

#### Layer 3: Application Development and Management Layer
- **Cloud Applications:** Supports data analytics, scientific computing, web services.
- **Application Components:** Multiple components/tasks that perform specific functions; Aneka manages execution and scaling.
- **Resource Management:** Oversees allocation and utilization; optimal allocation based on demands.
- **Monitoring and Control:** Monitors performance and health; detects anomalies.
- **Security and Access Control:** Authentication, authorization, encryption.

### Key Features of Aneka

> 📖 *Source: Rajeev Sir's Unit-3.pdf*

| Feature | Description |
|---|---|
| **Multiple Programming Models** | Task Programming, Thread Programming, and MapReduce Programming |
| **Resource Management** | Dynamic provisioning and efficient utilization of physical and virtual resources |
| **Multi-Cloud Integration** | Integrates with Amazon EC2, Azure, GoGrid; creates multi-cloud environments |
| **Dynamic Scalability** | Harnesses multiple VMs/physical machines to accelerate results |
| **Extensible Architecture** | Modular design; customizable for specific application needs |
| **Task Scheduling** | Algorithms for efficient resource allocation based on workload, priority, availability |
| **Monitoring & Management** | Tools for monitoring performance, managing deployment and scaling |
| **Security & Privacy** | Protects sensitive data; ensures distributed application integrity |

### Limitations of Aneka
1. **Not a full cloud provider** — needs to integrate with IaaS resources (AWS, Azure).
2. **Licensing & Cost** — Commercial software by Manjrasoft; licensing fees may be required.
3. **Smaller community** — Less documentation/support compared to AWS/Azure.
4. **Scalability dependent** on underlying cloud infrastructure configuration.

---

## 📝 Quick Revision Summary

| Topic | Key Points |
|---|---|
| Block Storage | Fixed-size blocks; LBA scheme; mountable; AWS EBS; region-bound |
| Object Storage | Objects + metadata; hashing; globally accessible; not mountable; AWS S3 |
| File Storage | Hierarchical; NFS/SMB; shared access; AWS EFS |
| EC2 | VMs; AMI images stored in S3; pay per instance time |
| S3 | Object storage; charges for data transfer |
| GAE | PaaS; serverless; auto-scaling; Python/Java/Node.js/Go/PHP |
| Azure | ARM → Entra ID → Networking → Core Services → Virtualization → Data Centers |
| OpenStack | NASA + Rackspace 2010; Nova/Neutron/Keystone/Cinder/Swift/Glance/Horizon/Heat/Ceilometer |
| Eucalyptus | AWS-compatible IaaS; CLC/CC/NC/Walrus/SC components |
| MapReduce | Map → Shuffle → Reduce; Google 2004; data locality |
| HDFS | NameNode (metadata) + DataNodes (blocks); 16-64MB blocks; 2-3x replication |
| YARN | Resource management in Hadoop; job scheduling |
| CloudSim | CLOUDS Lab Melbourne; Buyya; simulation toolkit; Datacenter/Cloudlet/Broker classes |
| Aneka | Manjrasoft PaaS; CLOUDS Lab; 3-layer architecture; multiple programming models |

---

## 📚 Sources

| Content | Source |
|---|---|
| Cloud Storage types, OpenStack components, GAE components, MapReduce, HDFS, Aneka architecture, CloudSim | **Manish Sir** — `Unit-3.pdf` |
| OpenStack step-by-step working, AWS services, Azure layers, GAE deployment flow, Eucalyptus components, Aneka features/limitations, CloudSim features | **Rajeev Sir** — `Unit-3.pdf` |
| Market-oriented cloud platforms (Amazon EC2, GAE comparison) | **Manish Sir** — `Market oriented Cloud Computing.pdf` |
