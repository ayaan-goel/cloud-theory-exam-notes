# Supplementary Notes for Unit 4: Advanced Topics in Cloud Computing

These notes serve as additions based on professor presentations (including Thomas Erl's Cloud Computing concepts), without modifying the original Unit 4 study guide.

---

## 1. Fundamental Cloud Security Concepts

*Source: Thomas Erl's Cloud Computing Concepts, Technology & Architecture*

### Basic Terms
- **Confidentiality:** Characteristic of something being made accessible only to authorized parties. In clouds, this pertains to restricting access to data in transit and storage.
- **Integrity:** Characteristic of not having been altered by an unauthorized party.
- **Authenticity:** Characteristic of something having been provided by an authorized source. Encompasses non-repudiation.
- **Non-repudiation:** The inability of a party to deny or challenge the authentication of an interaction.
- **Availability:** Being accessible and usable during a specified time period.
- **Threat:** A potential security violation that can challenge defenses to breach privacy or cause harm.
- **Vulnerability:** A weakness that can be exploited (due to insufficient security controls).
- **Risk:** The possibility of loss or harm arising from performing an activity.

### Threat Agents (Attackers)
- **Anonymous Attackers:** Non-trusted consumer without permissions (external software programs). Often resort to bypassing accounts or stealing credentials.
- **Malicious Service Agent:** A service agent (or program pretending to be one) with compromised or malicious logic.
- **Trusted Attacker:** Attacks from within a cloud's trust boundaries by abusing legitimate credentials.
- **Malicious Insider:** Threat agents acting on behalf of the cloud provider (e.g., current/former employees with access to premises).

### Specific Cloud Security Threats
1. **Traffic Eavesdropping:** Data intercepted passively by malicious agents to gather information (e.g., passwords).
2. **Malicious Intermediary:** Messages intercepted and *altered* by a malicious service agent.
3. **Denial of Service (DoS):** Overloading IT resources (CPU, memory, network traffic) so they cannot function properly.
4. **Insufficient Authorization:** Attackers gaining direct access through poorly managed cloud APIs.
5. **Weak Authentication:** Attackers easily cracking weak passwords.
6. **Virtualization Attack:** Exploiting vulnerabilities in the virtualization platform to compromise the underlying physical server.
7. **Overlapping Trusted Boundaries:** Physical resources are shared; malicious consumers target shared IT resources to compromise other consumers sharing the same boundary.

### Additional Security Considerations
- **Flawed Implementation:** Substandard design or configuration leading to vulnerabilities.
- **Security Policy Disparity:** Differences between a consumer's internal policies and the provider's policies.
- **Contracts:** SLAs and contracts must define liability and indemnity.
- **Risk Management:** Requires formal risk assessment, risk treatment (mitigation), and risk control (monitoring).

---

## 2. Federated Cloud Architecture Details

**Definition:** Cloud federation manages consistency and access controls when two or more independent geographically distinct Clouds share authentication, files, computing resources, or access to storage.

### Three Key Components
1. **Cloud Broker:** Interacts with coordinator, analyzes SLA/resources, and finalizes deals for the client.
2. **Cloud Coordinator.**
3. **Cloud Exchange:** Offers services like:
   - *Database Repository:* Directory where brokers announce resources/prices.
   - *Dealer:* Third party between broker and coordinator.
   - *Bank:* Facilitates financial transactions between vendors and clients.

### Functional Properties of Cloud Federation
1. **Authentication:** Cross-domain access credential management.
2. **Integrity:** Maintaining consistent resources.
3. **Monitoring:** Global monitoring and Monitoring as a Service (MaaS).
4. **Object:** Marketing objects (IaaS, PaaS, SaaS) passed through federation.
5. **Contracts:** Federation Level Agreements (FLA).
6. **Provisioning:** Allocating services manually or automatically.
7. **Service Management:** Discovers and publishes federation services.
8. **Interoperability:** Seamless interaction between disparate cloud systems.
9. **Commercialization:** Publishing offers to a central entity for purchasing.

### Types of Federation
- **Permissive Federation:** Connects clouds without verifying identity via DNS (susceptible to domain spoofing).
- **Verified Federation:** Verifies identity using DNS lookups (prevents spoofing, but unencrypted).
- **Encrypted Federation:** Requires Transport Layer Security (TLS) and mutual authentication via certificates.
- **Trusted Federation:** Requires TLS and digital certificates authorized by a Trusted Certificate Authority (CA).

---

## 3. Green Cloud Computing Additions

### Scheduling Algorithms in Green HPC
- **DVS-based Cluster Scheduling:** Dynamic Voltage Scaling to reduce power.
- **EDF-based Scheduling (Earliest Deadline First):** Scheduler executes the task with the earliest deadline.
- **Proportional Share-based Scheduling:** Multiple tasks share processor performance in proportion to each task's assigned weight.

### Green Open Cloud (GOC) Framework
- **Goal:** Curb energy consumption of Clouds without sacrificing QoS.
- Uses **prediction algorithms** to avoid frequent on/off cycles of servers.
- Relies on physical energy sensors (wattmeters).
- Manages **VM reallocation** in two steps:
  1. Selection of VMs to migrate.
  2. Determining new placement of these VMs on physical hosts.
