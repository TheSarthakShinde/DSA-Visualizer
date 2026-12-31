"""Single source of truth for the AlgoSketch System Design Mastery Index (Coming Soon)."""

SD_MODULES = [
    {
        "num": "01",
        "id": "fundamentals",
        "title": "Fundamentals & Scaling",
        "subtitle": "Traffic growth, load balancing, and distributed tradeoffs",
        "topics": [
            {
                "key": "scaling",
                "title": "Horizontal vs Vertical Scaling",
                "summary": "Simulate rising RPS and compare upgrading one server versus adding stateless nodes behind a proxy.",
                "difficulty": "Core",
                "slug": None,
            },
            {
                "key": "load_balancer",
                "title": "Load Balancers & Reverse Proxy",
                "summary": "Compare Round Robin, Least Connections, and IP Hash routing with live node failure failover.",
                "difficulty": "Core",
                "slug": None,
            },
            {
                "key": "cap_theorem",
                "title": "CAP Theorem & Consistency",
                "summary": "Trigger a network partition and watch CP vs AP systems trade availability against stale reads.",
                "difficulty": "Core",
                "slug": None,
            },
        ],
    },
    {
        "num": "02",
        "id": "storage",
        "title": "Databases & Storage",
        "subtitle": "SQL, NoSQL, sharding, replication, and indexing",
        "topics": [
            {
                "key": "sql_nosql",
                "title": "SQL vs NoSQL & Sharding",
                "summary": "Watch range vs hash sharding distribute rows across database nodes and expose hot-spot shards.",
                "difficulty": "Core",
                "slug": None,
            },
            {
                "key": "replication",
                "title": "Replication & Read Replicas",
                "summary": "Trace leader-follower sync vs async writes and observe replication lag during traffic spikes.",
                "difficulty": "Intermediate",
                "slug": None,
            },
            {
                "key": "db_indexing",
                "title": "Database Indexing (B-Tree & LSM)",
                "summary": "Compare full table scans against B-Tree lookups and visualize write amplification on LSM trees.",
                "difficulty": "Intermediate",
                "slug": None,
            },
        ],
    },
    {
        "num": "03",
        "id": "caching",
        "title": "Caching & Content Delivery",
        "subtitle": "Cut latency and protect databases from overload",
        "topics": [
            {
                "key": "caching_strategies",
                "title": "Cache-Aside, Write-Through & Eviction",
                "summary": "Animate cache hits/misses, TTL expiry, and compare LRU vs LFU eviction step by step.",
                "difficulty": "Core",
                "slug": None,
            },
            {
                "key": "cdn",
                "title": "CDN & Edge Caching",
                "summary": "Route global users to the nearest edge POP and measure latency drops versus origin fetches.",
                "difficulty": "Core",
                "slug": None,
            },
        ],
    },
    {
        "num": "04",
        "id": "async",
        "title": "Async, Messaging & Hashing",
        "subtitle": "Queues, rate limiters, and dynamic ring partitioning",
        "topics": [
            {
                "key": "message_queues",
                "title": "Message Queues & Pub/Sub",
                "summary": "Decouple slow producers and consumers with Kafka-style partitions, topics, and backpressure.",
                "difficulty": "Intermediate",
                "slug": None,
            },
            {
                "key": "rate_limiting",
                "title": "Rate Limiting Algorithms",
                "summary": "Send request bursts through Token Bucket, Leaky Bucket, and Sliding Window counters.",
                "difficulty": "Intermediate",
                "slug": None,
            },
            {
                "key": "consistent_hashing",
                "title": "Consistent Hashing Ring",
                "summary": "Add or remove servers on the hash ring and see how virtual nodes minimize key remapping.",
                "difficulty": "Advanced",
                "slug": None,
            },
        ],
    },
    {
        "num": "05",
        "id": "reliability",
        "title": "Reliability & Observability",
        "subtitle": "Fault tolerance, retries, metrics, and tracing",
        "topics": [
            {
                "key": "circuit_breaker",
                "title": "Circuit Breakers, Retries & Backoff",
                "summary": "Stop cascading failures with Closed / Open / Half-Open states and jittered exponential backoff.",
                "difficulty": "Intermediate",
                "slug": None,
            },
            {
                "key": "observability",
                "title": "Monitoring, Logs & Distributed Tracing",
                "summary": "Follow a trace ID across microservices to pinpoint latency spikes, errors, and bottlenecks.",
                "difficulty": "Intermediate",
                "slug": None,
            },
        ],
    },
    {
        "num": "06",
        "id": "case_studies",
        "title": "Classic Design Case Studies",
        "subtitle": "End-to-end interview architectures visualized",
        "topics": [
            {
                "key": "url_shortener",
                "title": "Design a URL Shortener",
                "summary": "Trace Base62 encoding, collision handling, Redis cache hot keys, and 301 vs 302 redirects.",
                "difficulty": "Core",
                "slug": None,
            },
            {
                "key": "news_feed",
                "title": "Design a News Feed (Fan-out)",
                "summary": "Compare Fan-out-on-Write vs Fan-out-on-Read for regular users and celebrity accounts.",
                "difficulty": "Advanced",
                "slug": None,
            },
            {
                "key": "chat_system",
                "title": "Design a Real-Time Chat System",
                "summary": "Explore WebSockets, presence heartbeats, offline inbox sync, and message ordering at scale.",
                "difficulty": "Advanced",
                "slug": None,
            },
        ],
    },
]
