# Unit 4: Advanced Topics in Cloud Computing

> **Exam Tip:** Focus on energy efficiency strategies, market-based cloud architecture (Cloud Broker/Exchange/Coordinator), types of cloud federation, cloud security threats (CSA list), security design principles, and AAA services.

---

## Table of Contents
1. [Energy Efficiency in Cloud Computing](#1-energy-efficiency-in-cloud-computing)
2. [Market-Based Management of Clouds](#2-market-based-management-of-clouds)
3. [Federated Clouds / InterCloud](#3-federated-clouds--intercloud)
4. [Security in Cloud Computing](#4-security-in-cloud-computing)
5. [Green Cloud Computing](#5-green-cloud-computing)

---

## 1. Energy Efficiency in Cloud Computing

> 📖 *Source: Manish Sir's Unit-4.pdf + Rajeev Sir's Unit-4.pdf*

**Energy efficiency in cloud computing** refers to the ability to **maximize the utilization of computing resources while minimizing energy consumption**.

It involves optimizing hardware, software, and data center operations to achieve the best possible **performance per unit of energy consumed**.

### Why It Matters
- Rapid growth of cloud adoption → large-scale data centers consuming enormous energy.
- Crucial for: reducing **carbon emissions**, lowering **operational costs**, ensuring **long-term sustainability**.

### Challenges in Achieving Energy Efficiency

| Challenge | Description |
|---|---|
| **Server Utilization** | Many servers operate at low utilization → wasted energy |
| **Cooling** | Data centers require significant energy for cooling systems |
| **Resource Allocation** | Inefficient allocation → underutilized servers and wasted energy |

### Strategies for Energy Efficiency

> 📖 *Source: Manish Sir's Unit-4.pdf*

#### 1. Virtualization
- Multiple VMs on a single physical server → improved resource utilization.
- **Server consolidation** → fewer physical machines → space and energy savings.
- **Dynamic scalability** → scale up/down based on demand → efficient resource allocation.

#### 2. Dynamic Resource Allocation
- **Automatic scaling** — Scales resources up/down in response to changing workload patterns.
- **Load balancing** — Distributes incoming workloads across resources; prevents bottlenecks.
- **Predictive analytics** — Analyzes historical data to anticipate future resource needs; reduces energy waste.

#### 3. Energy-Aware Scheduling
Scheduling algorithms prioritize tasks to **minimize energy consumption** while meeting performance requirements.
- **Task prioritization** — Critical tasks executed efficiently; less critical tasks deferred.
- **VM consolidation and migration** — Consolidate VMs onto fewer servers; migrate VMs to lower energy servers.
- **Power management policies** — Power down idle servers; adjust CPU frequencies (DVFS — Dynamic Voltage Frequency Scaling) during low demand.

#### 4. Energy-Efficient Data Center Design

| Design Strategy | Description |
|---|---|
| **Efficient cooling systems** | Cold aisle/hot aisle containment; free cooling (outside air); advanced cooling technologies |
| **Renewable energy integration** | Solar, wind, hydroelectric power; on-site generation or renewable energy credits |
| **Energy-efficient hardware** | Energy Star-certified servers; low-power networking equipment |

### Data Center Cooling Methods

> 📖 *Source: Rajeev Sir's Unit-4.pdf*

**Air Cooling:**
- **Cold and Hot Aisle:** Organize equipment into cold and hot aisles → cold air reaches equipment directly; hot air efficiently exhausted.
- **Free Cooling:** Use naturally cold outside air during colder seasons to directly cool the data center.

**Liquid Cooling:**
- Use water or other liquids to absorb and carry away heat from equipment.

### Case Studies

**Google's Data Center Efficiency:**
- **Advanced Cooling Systems** — Evaporative cooling and thermal management.
- **Power Distribution** — DC power distribution and high-voltage systems to minimize power losses.
- **Renewable Energy** — Invests in solar and wind; aims for 100% renewable energy for all data centers.

**Microsoft's Cloud Sustainability:**
- **Renewable Energy Procurement** — Long-term contracts for wind, solar, hydroelectric power; near 100% renewable.
- **Energy-Efficient Design** — Modular data centers, advanced cooling, server efficiency improvements.
- **Carbon Reduction** — Carbon offset programs; Carbon Capture and Storage (CCS); aims for carbon neutrality.

### Best Practices for Energy Efficiency
1. Conduct **regular energy audits** — assess usage and identify areas for improvement.
2. **Optimize workloads** — consolidate workloads; use energy-efficient hardware.
3. Implement **power management policies** — automatically adjust resource allocation based on demand.
4. Invest in **renewable energy** — source renewable energy for data centers.

---

## 2. Market-Based Management of Clouds

> 📖 *Source: Manish Sir's Unit-4.pdf + Manish Sir's Market oriented Cloud Computing.pdf + Rajeev Sir's Unit-4.pdf*

**Market-based management (MBM)** revolutionizes resource allocation by applying **economic principles** to cloud computing.

- Rather than fixed pricing, MBM treats cloud resources as **commodities** subject to laws of **supply and demand**.
- Uses **dynamic pricing mechanisms** to optimize resource utilization and foster efficiency.

> **Buyya's definition (2008):** *"A Cloud is a type of parallel and distributed system consisting of a collection of inter-connected and virtualised computers that are dynamically provisioned and presented as one or more unified computing resources based on service-level agreements established through negotiation between the service provider and consumers."*

### Key Concepts

#### 1. Resource Pricing
Cloud providers offer VMs, storage, and bandwidth at **varying prices** based on demand, availability, and QoS.

| Pricing Model | Description |
|---|---|
| **Pay-per-use** | Charged based on actual resource consumption |
| **Spot pricing** | Resources auctioned to highest bidder; take advantage of price fluctuations |
| **Reserved instances** | Reserve resources in advance at discounted rates |
| **Auctions** | Providers use auction mechanisms to allocate resources to highest bidder |

#### 2. Elasticity
- Cloud resources **scale up or down** in response to workload demands.
- **Pricing elasticity** — As demand ↑, prices ↑ (scarcity); as demand ↓, prices ↓ (encourage utilization).

### Market-Oriented Cloud Architecture

> 📖 *Source: Manish Sir's Market oriented Cloud Computing.pdf — Figure 3*

Four main entities in market-oriented cloud:

| Entity | Role |
|---|---|
| **Users/Brokers** | Submit service requests from anywhere; brokers act on behalf of users |
| **SLA Resource Allocator** | Interface between cloud service provider and external users/brokers |
| **VMs** | Multiple VMs started/stopped dynamically on a single physical machine |
| **Physical Machines** | Data center servers providing actual computing resources |

#### SLA Resource Allocator Components:

| Component | Function |
|---|---|
| **Service Request Examiner & Admission Control** | Interprets submitted requests for QoS; decides accept/reject; prevents overloading |
| **Pricing** | Decides how service requests are charged (peak/off-peak, fixed/dynamic, supply/demand) |
| **Accounting** | Maintains actual resource usage records; computes final cost for users |
| **VM Monitor** | Keeps track of VM availability and resource entitlements |
| **Dispatcher** | Starts execution of accepted service requests on allocated VMs |
| **Service Request Monitor** | Tracks execution progress of service requests |

### Cloud Broker, Exchange, and Coordinator

> 📖 *Source: Manish Sir's Unit-4.pdf + Rajeev Sir's Unit-4.pdf*

#### Cloud Broker
- Acts **on behalf of the customer**.
- Interacts with cloud coordinator; analyzes **SLA agreements** and resources offered by different providers in cloud exchange.
- Finalizes the **most appropriate deal** for their client.

#### Cloud Exchange
- Acts as **moderator** between cloud coordinator and cloud broker.
- **Database Repository** — Acts as directory where cloud brokers announce resources/services/prices; customers search for suitable deals.
- **Dealer** — Third party maintaining policies and regulating interactions; ensures fair and standardized transactions.
- **Bank** — Facilitates financial transactions between cloud vendors and clients.
- Maps demands of cloud broker to available services; tracks cost, demand patterns, available providers.

#### Cloud Coordinator
- Manages cloud enterprises and their membership.
- Allocates cloud resources based on **QoS demanded** and credits in the cloud bank.
- Develops **marketing and pricing policies** based on SLA policies.

### Vendor Lock-in

> 📖 *Source: Manish Sir's Unit-4.pdf + Rajeev Sir's Unit-4.pdf*

**Vendor lock-in** is a situation where a customer using a product or service **cannot easily transition** to a competitor's product or service.

- Achieved by developing **platform-dependent** IT solutions with proprietary software/hardware.
- Usually a result of **proprietary technologies** incompatible with competitors.
- Moving data between providers often requires moving it back to customer site first, then to the new provider.

**How to Avoid Vendor Lock-in:**
- Read the **fine print** of provider's policies; ask about data migration.
- Ask if the provider offers **data migration tools**.
- Choose providers supporting **emerging industry standards** like **CDMI** (Cloud Data Management Interface) by SNIA.

### Benefits of Market-Based Management

| Benefit | Description |
|---|---|
| **Efficiency** | Aligns supply with demand; minimizes underutilization and overprovisioning |
| **Flexibility** | Users adjust resource levels in real-time; take advantage of pricing fluctuations |
| **Innovation** | Encourages competition; incentivizes new pricing models, services, and technologies |

### Challenges of MBM

| Challenge | Description |
|---|---|
| **Complexity** | Complex pricing/allocation/optimization algorithms; users need expertise |
| **Fairness & Transparency** | Risk of market manipulation, price discrimination; needs regulatory frameworks |

---

## 3. Federated Clouds / InterCloud

> 📖 *Source: Manish Sir's Unit-4.pdf + Rajeev Sir's Unit-4.pdf*

**Federated Cloud** (InterCloud) is formed by **connecting the cloud environments of several cloud providers** using a common standard.

> *"Cloud federation manages consistency and access controls when two or more independent geographically distinct Clouds share either authentication, files, computing resources, command and control or access to storage resources."*

- Helps providers **easily scale up resources** to match business needs.
- Customers consume cloud services with a **pay-as-you-go** pricing model.

### Cloud Federation Reference Stack Layers

| Layer | Description |
|---|---|
| **1. Infrastructure Layer** | Physical and virtual infrastructure — servers, networking equipment, virtualization technologies, SDN solutions |
| **2. Interoperability Layer** | Standard protocols, APIs, and interoperability frameworks for data exchange, resource discovery, and service invocation across heterogeneous platforms |
| **3. Governance and Policy Layer** | Policies, agreements, governance frameworks governing resource allocation, access control, security, and compliance |
| **4. Resource Management Layer** | Resource provisioning, allocation, scheduling mechanisms that dynamically adjust to workload demands and availability |
| **5. Security and Compliance Layer** | Security measures, encryption, compliance frameworks protecting data and applications |
| **6. Service Layer** | Higher-level services — SaaS, PaaS, IaaS offerings from cloud providers |

### Types of Federation

| Type | Description | Security Level |
|---|---|---|
| **Permissive Federation** | Interconnects two clouds **without verifying** peer cloud identity — uses DNS lookups. Emphasizes open standards. Risk: **domain spoofing**. | ⭐ (Lowest) |
| **Verified Federation** | Interconnects only after **peer cloud identity verified** via DNS information. Prevents spoofing but connection still **not encrypted**. Risk: **DNS attack**. | ⭐⭐ |
| **Encrypted Federation** | Interconnects only if peer cloud supports **TLS**. Peer provides digital certificate → **mutual authentication**. Still weak identity verification. | ⭐⭐⭐ |
| **Trusted Federation** | Interconnects only if peer cloud supports **TLS AND provides a digital certificate authorized by a trusted CA** (Certification Authority). Strongest. | ⭐⭐⭐⭐ (Highest) |

---

## 4. Security in Cloud Computing

> 📖 *Source: Manish Sir's Unit-4.pdf + Rajeev Sir's Unit-4.pdf*

**Cloud security** is an evolving sub-domain of computer security and network security. It refers to a broad set of **policies, technologies, and controls** deployed to protect data, applications, and infrastructure in cloud computing.

- Addresses both **physical and logical security** issues.
- Key concerns: **identity management, privacy, and access control** (due to cloud's shared nature).

### What Makes Cloud Security Different from Traditional Security?

| Aspect | Traditional | Cloud |
|---|---|---|
| **Perimeters** | Physical firewalls at fixed locations | Perimeter is worldwide — no single boundary |
| **Data Ownership** | Organization clearly owns and controls all data | Must establish who controls data; provider has access |
| **Complexity** | Simpler, fixed infrastructure | Dozens of different services and solutions |

### Why Cloud Brings New Security Threats

Cloud security problems arise from three sources:
1. **Consumer loss of control** — Data, apps, resources at provider; identity management handled by cloud; provider manages access control rules.
2. **Lack of trust mechanisms** — Consumer relies on provider for data security, availability, monitoring.
3. **Multi-tenancy** — Multiple independent users share same physical infrastructure → attacker can legitimately be on same physical machine as target.

### Who is the Attacker?
- **Insider:** Malicious employees at client; malicious employees at cloud provider; cloud provider itself.
- **Outsider:** Intruders; network attackers.

### Primary Goals of Information Security (CIA+)

| Goal | Description |
|---|---|
| **Data Confidentiality** | Data contents not made available/disclosed to unauthorized users. Only authorized users can access; even CSPs should not gain info about data without permission. |
| **Data Access Controllability** | Data owner can selectively restrict access; fine-grained access control (different users get different privileges). Access authorization controlled only by owner. |
| **Data Integrity** | Maintaining accuracy and completeness of data. Data should not be illegally tampered, improperly modified, deliberately deleted, or maliciously fabricated. Owner can detect corruption or loss. |

### Cloud Security Services — AAA

> 📖 *Source: Manish Sir's Unit-4.pdf + Rajeev Sir's Unit-4.pdf*

#### (1) Authentication
- Process of **confirming the identity** of the user.
- Typical: username + password.
- Stronger methods: **x.509 certificates, one-time passwords, device fingerprinting**.
- Can be combined for stronger multi-factor authentication.

#### (2) Authorization
- Determining **what the user is allowed to do** — second step after authentication.
- Typically handled by the application.
- Based on user identity + additional attributes (role, title).
- Goal: centralize authorization policy decisions regardless of user/application location.

#### (3) Accountability
- Organization is **responsible** for personal information under its control.
- Achieved by attaching policies to data and mechanisms ensuring policies are adhered to by all parties.

#### (4) Audit Logging
- Track **what applications users are accessing and when** — both security and regulatory need.
- Challenge: users/applications no longer stay within the enterprise.
- Multiple failed authentication events → highlight potential security/fraud.

### Security Design Principles

> 📖 *Source: Manish Sir's Unit-4.pdf*

| Principle | Description |
|---|---|
| **1. Secure the weakest link** | Security is a chain — only as strong as weakest component. Attackers go after weakest points (rarely the security feature itself). |
| **2. Defend in depth** | Defend against attacks using several **independent methods**. Multilayer protection — if one layer breaks, next layer provides protection. |
| **3. Fail secure** | On failure, access/data is **denied** (fail-secure) or minimum harm caused (fail-safe). E.g., fire: fail-safe → unlock doors (escape); fail-secure → lock doors (prevent unauthorized access). |
| **4. Grant least privilege** | Users/processes get only the **minimum access** needed to perform their task (principle of minimal privilege). |
| **5. Economize mechanism** | Complexity is the enemy of security. Keep systems simple — simpler systems have fewer failure points. |
| **6. Authenticate requests** | Be reluctant to trust. Don't let just anyone call your API. Check for spoofing; anticipate injection attacks, XSS, etc. |
| **7. Control access** | Every access and every object checked **every time**. If permissions change, systematically recheck. Don't cache authority-granting results. |
| **8. Make security usable** | If security mechanisms are too annoying, users circumvent them. Balance security with usability. |
| **9. Audit and monitor** | Record actions taken and who performed them. Contributes to disaster recovery and accountability. |
| **10. Assume secrets are not safe** | Never assume secrets (keys, passwords) will remain private forever. |

### Security Stack by Service Model

| Service Model | Security Responsibility |
|---|---|
| **IaaS** | Entire infrastructure from facilities to hardware — provider secures infra; customer secures OS/apps |
| **PaaS** | Application, middleware, database, messaging supported by IaaS — shared responsibility |
| **SaaS** | Self-contained operating environment: content, presentation, apps, management — provider handles most |

### Security in Cloud Computing — Key Areas

> 📖 *Source: Manish Sir's Unit-4.pdf*

#### 1. Data Protection
- **Encryption** — Encrypt data at rest and in transit; strong algorithms; key management.
- **Access Controls** — RBAC (Role-Based Access Control); MFA (Multi-Factor Authentication).
- **Data Residency** — Store data in specific geographical locations per regulatory requirements.

#### 2. Network Security
- **Perimeter Security** — Firewalls, IDPS (Intrusion Detection/Prevention), VPNs.
- **Segmentation** — Isolate workloads and applications; limit attack surface.
- **Secure Connectivity** — TLS and SSL for encrypted communication.

#### 3. Identity and Access Management (IAM)
- **Authentication** — SSO (Single Sign-On); biometric authentication.
- **Authorization** — Granular access controls; least privilege principles.

#### 4. Compliance and Governance
- **Compliance Frameworks** — HIPAA, GDPR, PCI DSS, SOC 2.
- **Audit Trails** — Logging and monitoring for compliance auditing and forensic analysis.
- **Cloud Governance** — Policies for resource provisioning, configuration, lifecycle management.

#### 5. Threat Detection and Incident Response
- **Threat Intelligence** — Machine learning to detect malware, phishing, unauthorized access.
- **Incident Response Plan** — Timely detection, containment, remediation.
- **Collaboration** — Communication with CSPs, incident response teams, regulators.

#### 6. Physical Security
- **Data Center Security** — Access controls, surveillance, environmental controls (temperature, humidity).
- **Supply Chain Security** — Vet suppliers; security assessments; monitor supply chain integrity.

#### 7. Disaster Recovery and Business Continuity
- **Backup and Recovery** — Regular data backups and DR plans.
- **Redundancy** — Geographically distributed data centers; failover mechanisms; high availability.

### Security Threats Identified by Cloud Security Alliance (CSA)

> 📖 *Source: Manish Sir's Unit-4.pdf*

| Threat | Description |
|---|---|
| **1. Abuse and Nefarious Use** | Attackers use cloud's anonymity and frictionless registration for spam, malware, illegal activities. IaaS providers most affected. |
| **2. Insecure Interfaces and APIs** | Cloud customers manage/interact via APIs. Insecure APIs → circumvented authentication, access control, encryption. |
| **3. Malicious Insiders** | Malicious employees at provider or client. Providers may not reveal access standards or employee monitoring. |
| **4. Shared Technology Issues** | Underlying IaaS components (CPU caches, GPUs) not designed for multi-tenant isolation. Hypervisor mediates — but not perfectly. Requires defense in depth. |
| **5. Data Loss or Leakage** | Data deletion, alteration without backup; storage on unreliable media; lost encoding key; devastating brand damage. |

### VM Theft and Security

> 📖 *Source: Manish Sir's Unit-4.pdf*

**VM Theft** = Attacker copies or moves a VM in an unauthorized manner due to inadequate control on VM files.
- A VM with copy and move restrictions **cannot run on a hypervisor installed on any other server**.

**Attack vectors:**
- **Shared Clipboard** — VMs sharing common memory (copy-paste buffer) → attacker can compromise via shared virtual address space.
- **Shared files/directory/network** — VMs sharing a file/directory → attacker implants Trojan to compromise them; compromising the network compromises the whole system.

### Cloud Security Best Practices

> 📖 *Source: Manish Sir's Unit-4.pdf*

1. **Always encrypt or mask sensitive data** — Architect apps to encrypt all sensitive data regardless of future operational model.
2. **Do NOT rely on IP address for authentication** — IPs in clouds are ephemeral; use SSL certificates (self-signed or from trusted CA).
3. **Log, Log, Log** — Centrally log all security events; logs are the only reliable data for forensic investigation. Periodically migrate logs to different cloud or enterprise data center (logs are ephemeral in elastic clouds).
4. **Continuously monitor cloud services** — Leverage logs from cloud services, APIs, and applications for security event correlation. Use Cloud Audit (cloudaudit.org from CSA).

### Cloud Security Architecture — Shared Responsibility

- **Public Cloud:** Security responsibilities **shared** between cloud customer and CSP.
  - **CSP responsible:** Routers, switches, load balancers, firewalls, hypervisors, storage networks, management consoles, DNS, cloud API.
  - **Customer responsible:** OS configuration, application security, user access management.
- **Private Cloud:** Customer manages **all aspects** of the cloud platform.

### CSP Security Maturity Principles (When Evaluating a Provider)
1. **Disclosure of security policies, compliance and practices** — Must comply with ISO 27001, CSA Cloud Controls Matrix.
2. **Disclosure when mandated** — Disclose data when legally required.
3. **Security architecture** — Disclose virtualization architecture details guaranteeing tenant isolation.
4. **Governance and Security Responsibility** — Clearly articulate who is responsible for what.
5. **Security Automation** — Support APIs for export/import of security event logs, change logs, user entitlements; continuous monitoring.

---

## 5. Green Cloud Computing

> 📖 *Source: Manish Sir's Unit-4.pdf (Energy Efficiency section)*

**Green Cloud Computing** refers to environmentally sustainable cloud computing practices — designing, manufacturing, operating, and disposing of computing infrastructure with **minimal environmental impact**.

### Key Principles of Green Cloud Computing

| Principle | Description |
|---|---|
| **Energy Efficiency** | Maximize performance per watt; reduce idle power consumption |
| **Renewable Energy** | Power data centers with solar, wind, hydroelectric sources |
| **Server Virtualization** | Consolidate workloads; reduce physical server count |
| **Power Usage Effectiveness (PUE)** | Metric: Total facility power / IT equipment power. Ideal PUE = 1.0 (all power goes to IT) |
| **Carbon Footprint Reduction** | Carbon offsetting, CCS (Carbon Capture and Storage) |
| **E-Waste Management** | Responsible disposal and recycling of outdated hardware |

### DVFS — Dynamic Voltage and Frequency Scaling
- A hardware technique to **reduce CPU power consumption** during periods of low demand.
- Nonlinear relationship between number of processes used and power consumption → opportunity for significant savings.
- Used alongside host consolidation to save energy.

### Green Cloud Techniques
1. **Dynamic VM Consolidation** — Migrate VMs to reduce active servers → power off idle servers.
2. **Energy-Aware Resource Scheduling** — Schedule tasks on energy-efficient VMs/hosts.
3. **Renewable Energy Integration** — Data centers powered by green energy sources.
4. **Cooling Optimization** — Hot/cold aisle containment; free cooling; liquid cooling.
5. **Carbon Offsetting** — Purchase carbon credits to compensate for unavoidable emissions.

---

## 📝 Quick Revision Summary

| Topic | Key Points |
|---|---|
| Energy Efficiency | Virtualization + Dynamic Allocation + Energy-Aware Scheduling + Data Center Design |
| DVFS | Dynamic Voltage Frequency Scaling → reduces CPU power during low demand |
| MBM | Economic principles; pay-per-use, spot pricing, reserved instances, auctions |
| SLA Resource Allocator | Examiner, Pricing, Accounting, VM Monitor, Dispatcher, Request Monitor |
| Cloud Broker | Acts for customer; analyzes SLA; finds best deal |
| Cloud Exchange | Moderator; database repository + dealer + bank |
| Cloud Coordinator | Manages enterprises; allocates resources; develops pricing policies |
| Vendor Lock-in | Platform dependency; use CDMI standard to avoid |
| Federated Cloud | Permissive → Verified → Encrypted → Trusted (increasing security) |
| Cloud Security | Multi-tenancy + Consumer loss of control + Lack of trust = main threats |
| CIA+ Goals | Confidentiality + Access Controllability + Integrity |
| AAA | Authentication + Authorization + Accountability + Audit Logging |
| CSA Threats | Abuse, Insecure APIs, Malicious Insiders, Shared Tech Issues, Data Loss |
| Security Principles | Weakest link, Defense in depth, Fail secure, Least privilege, Economize, Authenticate, Control Access, Make Usable, Audit, Assume Secrets Unsafe |
| VM Theft | Unauthorized copy/move of VM; shared clipboard/files as attack vectors |
| Green Cloud | PUE metric; DVFS; renewable energy; VM consolidation; carbon offsetting |

---

## 📚 Sources

| Content | Source |
|---|---|
| Energy efficiency strategies, data center design, MBM architecture, federated cloud layers, cloud security threats (CSA), AAA, security design principles, VM theft, security best practices | **Manish Sir** — `Unit-4.pdf` |
| Energy challenges, cooling methods, case studies (Google, Microsoft), vendor lock-in, types of federation, cloud security differences, primary security goals | **Rajeev Sir** — `Unit-4.pdf` |
| Market-Oriented Cloud Architecture, SLA Resource Allocator components, Cloud Broker/Exchange/Coordinator, Buyya's definition | **Manish Sir** — `Market oriented Cloud Computing.pdf` |
| Green Cloud Computing concepts (DVFS, PUE, consolidation) | **Self-compiled from Manish Sir's** `Energy Efficient Cloud Computing.pdf` |
