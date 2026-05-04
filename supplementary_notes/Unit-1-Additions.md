# Supplementary Notes for Unit 1: Foundations of Cloud Computing

These notes serve as additions based on professor presentations and class examples, without modifying the original Unit 1 study guide.

---

## 1. Key Components of Distributed Architectures

When designing or understanding distributed systems, these 6 key components are critical:

1. **Nodes:** Individual computers or servers. Each node runs its own instances of applications and services.
2. **Network:** The communication infrastructure connecting all nodes.
3. **Middleware:** A software layer that provides a programming model for developers and masks the heterogeneity of the underlying network, hardware, and OS. It simplifies creating complex distributed systems.
4. **Shared Data/Database:** Where the system stores and retrieves data. Data could be distributed, replicated, or partitioned across multiple nodes.
5. **Distributed Algorithms:** The rules and procedures nodes follow to communicate and coordinate, enabling them to work together even during node failure or network unreliability.
6. **System Management Tools:** Tools to manage, monitor, and troubleshoot the system (load balancing, fault tolerance, configuration).

## 2. Distributed System Architectures

### Peer-to-Peer (P2P) Architecture
- **Concept:** Operates without centralized control. Any node (peer) can function as both a client and a server.
- **Pros:** Decentralized, highly scalable, and no single point of failure.
- **P2P vs Grid Computing:** 
  - *P2P* is often decentralized, relying on voluntary resources (e.g., file sharing, SETI@home).
  - *Grid* is more centralized in its control structure, designed for complex scientific/engineering tasks, and deals with a more powerful, diverse, and highly interconnected set of resources than P2P.

### Middleware in Distributed Systems
- **Definition:** An intermediate layer of software sitting between the application and the network.
- **Purpose:** Provides common services such as authentication, authorization, I/O translation, error handling, and compilation for specific architectures.

## 3. Distributed OS Concepts (Additions)

### Applications Area of Distributed Systems
- **Finance:** Online Banking, E-commerce (Amazon, eBay).
- **Information Society:** Search engines, Social Networking.
- **Cloud Technologies:** AWS, Azure, Salesforce.
- **Healthcare & Education:** Health Informatics, E-learning.
- **Environment Management:** Sensor technologies.

### Cluster Computing Context
- Clusters evolved due to four trends in the 1980s: High-performance microprocessors, high-speed networks, standard tools for distributed computing, and the increasing need for accessible computing power vs traditional expensive supercomputers.
