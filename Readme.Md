Assignment Overview:
You are given a cost optimization challenge where:

Billing records are stored in Azure Cosmos DB.

The system is read-heavy, but records older than 3 months are rarely accessed.

Cosmos DB storage costs have grown significantly due to data volume (2M+ records, ~300 KB each).

Your goal is to reduce costs without:

Losing data ✅

Causing downtime ✅

Changing API contracts ✅

High-Level Solution Approach
To optimize cost without compromising availability or changing APIs:

🔹 1. Use Tiered Storage: Hot + Cold
Store recent (≤ 90 days) billing records in Cosmos DB.

Move older (> 90 days) records to Azure Blob Storage (Cool tier).

Blob storage is much cheaper (up to 80–90% savings).

🔹 2. Keep API Logic Intact
Your HTTP-triggered Azure Function will:

First check Cosmos DB for the record.

If not found, fall back to Blob Storage.

🔹 3. Use Azure Function (Timer Trigger) for Archival
Run a daily timer function to:

Query Cosmos DB for old records

Move them to Blob Storage

Delete them from Cosmos DB to reduce cost

🔹 4. Optional: Restore Tool
Provide a script (restore_from_blob.py) to restore data from Blob to Cosmos if needed.

Architecture Diagram
Here’s a simple logical view:


                         +----------------------+
                         |     Client/API Call   |
                         +----------------------+
                                   |
                                   v
                        +------------------------+
                        |   Azure Function (API)  |
                        +------------------------+
                            |               |
                  +---------+               +----------+
                  |                                    |
        +------------------+              +---------------------+
        |  Cosmos DB (Hot) |              |  Azure Blob (Cold)  |
        +------------------+              +---------------------+
                  |                                    ^
                  | (Timer Trigger)                    |
                  v                                    |
        +------------------------+         (Read fallback if not in Cosmos)
        | Azure Function (Archive) |
        +------------------------+

Why This Works:

| Requirement                      | Handled? | How                                                              |
| -------------------------------- | -------- | ---------------------------------------------------------------- |
| Reduce cost                      | ✅        | Offload old data to Blob Storage (Cool tier)                     |
| No downtime                      | ✅        | Cosmos DB and Blob read fallback ensures availability            |
| No API changes                   | ✅        | Logic is implemented in the backend, API contract stays the same |
| Simplicity                       | ✅        | Uses basic Azure Function patterns (HTTP + Timer)                |
| Easy to restore archived records | ✅        | `restore_from_blob.py` script                                    |


 Technologies Used:

 | Layer              | Tech                     |
| ------------------ | ------------------------ |
| API Layer          | Azure Functions (Python) |
| Hot Storage        | Azure Cosmos DB          |
| Cold Storage       | Azure Blob Storage       |
| Scheduler/Archival | Azure Functions (Timer)  |
| Config/Secrets     | Azure Key Vault / env    |
| Rollback/Recovery  | Python Script            |
| Testability        | PyTest                   |

Cost Optimization:

Step-by-Step Cost Comparision:
Let’s calculate based on the info from the assignment:

🔢 Your Current Data Volume
Total records: 2 million+

Record size: 300 KB max

Let’s assume average record size: 250 KB

So total size:
2,000,000 × 250 KB = 500,000,000 KB = 476.8 GB ≈ 500 GB

📌 Cosmos DB Pricing (Assuming Provisioned Throughput)
Approx: $0.25 per GB/month (for storage)
Plus Request Units (RUs) cost — much higher for read-heavy workloads.

✅ Storage cost:
bash
Copy
Edit
500 GB × $0.25 = $125/month
⚠️ RU Cost (read-heavy workload):
If you provision, say, 10,000 RU/s, that’s:

bash
Copy
Edit
$0.008 per RU/s/hr × 10,000 RUs × 24 hrs × 30 days = ~$1,728/month
So total Cosmos DB cost (storage + compute):
👉 ~$1,800/month or more


Blob Storage Pricing (Cool/Archive):


| Tier        | Storage Cost / GB | Access Cost / 10K reads | Retrieval Speed |
| ----------- | ----------------- | ----------------------- | --------------- |
| **Cool**    | \~\$0.01–\$0.015  | \~\$0.01                | Seconds         |
| **Archive** | \~\$0.002         | \~\$0.10                | Minutes (slow)  |

Let’s assume you move 80% of data (1.6 million records = 400 GB) to Cool tier Blob Storage.

Blob Storage cost:

400 GB × $0.015 = $6/month

Even adding some read costs, it’s negligible unless you frequently access old data.

 Estimated Savings:

 | Resource               | Before (Cosmos only) | After (Hybrid)      |
| ---------------------- | -------------------- | ------------------- |
| Cosmos Storage         | \$125                | \$25 (100 GB left)  |
| Cosmos RU Costs        | \$1,728              | \$900 (fewer reads) |
| Blob Storage (Cool)    | \$0                  | \$6                 |
| **Total Monthly Cost** | \~\$1,850            | **\~\$930**         |


Key Factors That Affect Savings:
More archival = more savings

Choose Cool over Archive for better performance unless reads are extremely rare.

Less RU pressure on Cosmos = fewer compute charges.

Blob storage scales cheaply even into TBs.

🔐 Bonus: Lower Cost, Same Security
You're moving from a high-performance transactional database to a cheap object storage — but keeping:

Access control

Encryption

Resilience

So you get savings without compromising security or availability.


promts i used in Chatgpt:


1. Give me the overview of the assignment and how to apparoach it with architecture diagram.
2. I have received a assignment to be frank i did not understand the assignment i want you to have a look and explain me what excatly it mean in a clear and understandable way.
3. Does this work without change in the api. 
4. Is there any drawbacks and loopholes to the above approach.
5. Does complete process and approach that you are suggesting is secure to do and i wanna make sure that there should not be any change in the api.
5. By using this approach how much cost can we reduce.
6. Give me the mitigation for each drawback.
7. Give me the overview and purpose of each code

