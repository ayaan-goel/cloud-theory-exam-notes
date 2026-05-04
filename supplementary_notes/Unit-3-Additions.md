# Supplementary Notes for Unit 3: Industrial Platforms & Developments

These notes serve as additions based on professor presentations and class examples, focusing on numerical problems for Hadoop.

---

## 1. Hadoop HDFS Block & Node Calculation

Hadoop HDFS distributes data across multiple DataNodes based on file size, block size, and a replication factor. In exams, you may be asked to calculate the total storage used and how many replicas are stored per node.

### Example Problem

**Given Values:**
- **Files to store:** 3 files
  - File A = 640 MB
  - File B = 128 MB
  - File C = 320 MB
- **Block size:** 128 MB
- **Replication factor:** 3
- **Number of DataNodes:** 4

**Step-by-Step Calculation:**

1. **Calculate Logical Blocks per file:**
   - File A: $640 \text{ MB} / 128 \text{ MB} = 5 \text{ blocks}$
   - File B: $128 \text{ MB} / 128 \text{ MB} = 1 \text{ block}$
   - File C: $320 \text{ MB} / 128 \text{ MB} = 2.5 \rightarrow 3 \text{ blocks}$ *(Note: Partial blocks consume a full logical block slot, but in HDFS they only occupy actual physical space equal to their size. For basic replica slot calculation, we count it as 3 blocks).*
   - **Total logical blocks** = $5 + 1 + 3 = 9 \text{ blocks}$

2. **Calculate Total Block Replicas:**
   - With a replication factor of 3, every block is copied 3 times.
   - Total block replicas stored = $9 \text{ blocks} \times 3 = 27 \text{ replica slots}$.

3. **Calculate Total Storage Used:**
   - Assuming the 3rd block of File C is full size for capacity planning:
   - Total storage = $27 \text{ replicas} \times 128 \text{ MB} = 3456 \text{ MB} \approx 3.375 \text{ GB}$.
   - *(Exact physical storage would be $(640+128+320) \times 3 = 1088 \times 3 = 3264 \text{ MB}$)*.

4. **Calculate Average Replicas per DataNode:**
   - Total replicas / Number of DataNodes
   - $27 / 4 = 6.75$ 
   - Each node will store approximately **7 replicas**.

5. **Determine Minimum Nodes Required:**
   - The minimum number of nodes required in the cluster must be at least equal to the **Replication Factor**.
   - Minimum nodes = 3.
   - *Reason:* If you have fewer nodes than the replication factor, multiple replicas of the same block would have to be stored on the same node, defeating the purpose of hardware fault tolerance.
