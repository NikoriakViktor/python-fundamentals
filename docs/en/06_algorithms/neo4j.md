---
title: "Neo4j: how the graph database works, with Cypher queries"
description: "Neo4j stores nodes and the relationships between them, and each node points directly to its relationships. A step to a neighbour needs no JOIN or index search."
---

# Neo4j: how the graph database works, with Cypher queries

**In short.** Neo4j stores nodes and the relationships between them, and each node points directly to its relationships. So a step to a neighbour needs no `JOIN` and no index search. Queries are written in the language Cypher: `MATCH (a)-[r]->(b) RETURN b`.

In the lab [BFS and Dijkstra for taxi dispatch in Python](15_graphs_lab.ipynb) Anna prepared her taxi graph for Neo4j and wrote her first Cypher queries. The queries make sense to her, but Maksym asks: "Why does a graph database follow connections faster than an ordinary database with tables and `JOIN`?" This page is the answer to his question. It is also a Cypher reference that Anna comes back to when she writes queries. The examples here use nodes with the label `Zone` and relationships with the properties `freq`, `avg_cost`, `avg_dist` and `weight`. The lab has a smaller model with the label `LabZone` and the properties `avg_cost` and `trips`, so change the names if you try these queries on its data.

The chapter [Graphs in Python: BFS, DFS and Dijkstra](14_graphs.ipynb) explains what a node and an edge are. A database is a program that stores data on disk and answers queries about it. You have already seen one such database, DuckDB, in the chapter [Python dictionaries, composite keys and taxi receipts](04_hashing_dispatcher.ipynb).


Neo4j is a **native graph database**.

This means that it doesn't store a graph as a set of tables. It physically organizes the data around two main things:

- `Node`: a vertex of the graph
- `Relationship`: a connection between two nodes

The main idea of Neo4j:

> connections are not computed at the time of the query: they are already physically stored in the database.

That is why Neo4j works well where you need to go from one object to another many times: routes, recommendations, social networks, fraud detection, logistics, taxi dispatch.


## 🧠 Neo4j Cypher: a reference with basic queries

---

## 🔹 What is Cypher?

Cypher is the declarative query language of Neo4j.

It lets you describe a graph with patterns:

- nodes → `( )`
- relationships → `[ ]`
- direction → `-->`

An example:

```cypher
(:Zone)-[:CONNECTED_TO]->(:Zone)
```

This means:

> a zone is connected to another zone

---

### 🔹 The basic logic of a query

A typical read query in Cypher has this structure:

```text
MATCH → find
WHERE → filter
RETURN → return
```

An example:

```cypher
MATCH (z:Zone)
RETURN z
LIMIT 10
```

---

### 🔍 1. Finding data (READ)

### MATCH

The main clause for searching.

```cypher
MATCH (z:Zone)
RETURN z
LIMIT 10
```

---

### MATCH with a condition

```cypher
MATCH (z:Zone {zone_id: 48})
RETURN z
```

---

### MATCH with a relationship

```cypher
MATCH (a:Zone)-[:CONNECTED_TO]->(b:Zone)
RETURN a, b
LIMIT 20
```

---

### WHERE

Filtering:

```cypher
MATCH (z:Zone)
WHERE z.zone_id > 100
RETURN z
```

---

### OPTIONAL MATCH

The counterpart of LEFT JOIN:

```cypher
MATCH (z:Zone)
OPTIONAL MATCH (z)-[:CONNECTED_TO]->(n:Zone)
RETURN z, n
```

---

### ORDER BY / LIMIT

```cypher
MATCH (z:Zone)-[r:CONNECTED_TO]->()
RETURN z, COUNT(r) AS connections
ORDER BY connections DESC
LIMIT 5
```

---

### ✍️ 2. Creating data (WRITE)

### CREATE

```cypher
CREATE (:Zone {zone_id: 999})
```

---

### CREATE a relationship

```cypher
MATCH (a:Zone {zone_id: 48}), (b:Zone {zone_id: 161})
CREATE (a)-[:CONNECTED_TO]->(b)
```

---

### MERGE (find or create)

```cypher
MERGE (z:Zone {zone_id: 48})
```

---

### MERGE with a relationship

```cypher
MATCH (a:Zone {zone_id: 48}), (b:Zone {zone_id: 161})
MERGE (a)-[:CONNECTED_TO]->(b)
```

---

### 🔄 3. Updating data

### SET

```cypher
MATCH (z:Zone {zone_id: 48})
SET z.name = "Central Zone"
```

---

### REMOVE

```cypher
MATCH (z:Zone {zone_id: 48})
REMOVE z.name
```

---

### ❌ 4. Deleting

### DELETE

```cypher
MATCH (z:Zone {zone_id: 999})
DELETE z
```

---

### DETACH DELETE

```cypher
MATCH (z:Zone {zone_id: 48})
DETACH DELETE z
```

(deletes the node together with its relationships)

---

### 🔗 5. Working with the graph

### Show the graph

```cypher
MATCH p = (:Zone)-[:CONNECTED_TO]->(:Zone)
RETURN p
LIMIT 50
```

---

### The neighbours of a node

```cypher
MATCH p = (:Zone {zone_id: 48})-[:CONNECTED_TO]->(z:Zone)
RETURN p
LIMIT 30
```

---

### A traversal over several levels (similar to BFS)

```cypher
MATCH p = (:Zone {zone_id: 48})-[:CONNECTED_TO*1..2]->(z:Zone)
RETURN p
LIMIT 50
```

---

### A weighted route

```cypher
MATCH p = (:Zone {zone_id: 48})-[r:CONNECTED_TO*1..3]->(z:Zone)
WITH z, p,
     REDUCE(cost = 0.0, rel IN r | cost + rel.avg_cost) AS total_cost
RETURN p, total_cost
ORDER BY total_cost ASC
LIMIT 10
```

---

### 📊 6. Aggregation

### COUNT

```cypher
MATCH (z:Zone)
RETURN COUNT(z)
```

---

### SUM

```cypher
MATCH ()-[r:CONNECTED_TO]->()
RETURN SUM(r.freq) AS total_trips
```

---

### AVG

```cypher
MATCH ()-[r:CONNECTED_TO]->()
RETURN AVG(r.avg_cost) AS avg_cost
```

---

### 🔁 7. WITH (a pipeline)

```cypher
MATCH (z:Zone)-[r:CONNECTED_TO]->()
WITH z, COUNT(r) AS connections
WHERE connections > 10
RETURN z, connections
```

---

### 📦 8. UNWIND (working with lists)

```cypher
UNWIND [1,2,3,4] AS x
RETURN x
```

---

### 🧱 9. Constraints and indexes

### Constraint

```cypher
CREATE CONSTRAINT zone_id IF NOT EXISTS
FOR (z:Zone)
REQUIRE z.zone_id IS UNIQUE;
```

---

### A check

```cypher
SHOW CONSTRAINTS;
```

---

### Index

The constraint above has already created an index for `zone_id`. A separate index is for another property, for example the name of the zone:

```cypher
CREATE INDEX zone_name_idx IF NOT EXISTS
FOR (z:Zone)
ON (z.name);
```

---

### 🧠 Conclusion

Cypher is a language for working with graphs through patterns.

The main idea:

```text
SQL → works with tables
Cypher → works with connections
```

Neo4j lets you:

* traverse a graph quickly
* find connections
* build routes
* analyse networks

```text
data → connections → graph → system
```

---

## 1. The main idea of the architecture: index-free adjacency

In a relational database, when we need to find related records, the database often runs a `JOIN`.

For example:

```sql
SELECT *
FROM zones z
JOIN trips t ON z.id = t.pickup_zone
JOIN zones z2 ON t.dropoff_zone = z2.id;
```

So the database has to match records between tables.

In Neo4j the relationship already exists physically:

```cypher
(:Zone)-[:CONNECTED_TO]->(:Zone)
```

So the query looks like a step from node to node:

```cypher
MATCH (a:Zone)-[:CONNECTED_TO]->(b:Zone)
RETURN a, b
```

Neo4j doesn't "search" each time for how these zones are connected.
It goes from a node to its relationships.

This is called:

> **Index-free adjacency**: neighbours are found without an index.

Each node has direct pointers to its relationships, and each relationship has pointers to its start node and its end node.

---


## 2. The physical storage model

Neo4j stores a graph in special files on disk.

The key idea:

> data is stored in records of a fixed size.

This lets Neo4j quickly find the physical place of a record by its internal ID.

In a simplified form:

```text
physical_address = record_id * record_size
```

So instead of a long search, the database can jump straight to the record it needs.

> Sections 2–6 describe the classic record format (the `neostore.*` files). Starting with Neo4j 2026.11, new databases use the `block` format by default: the names of its files start with `block.`, and the properties lie next to their node or relationship. The format of an older database doesn't change by itself.

---

## 3. The node store

The file:

```text
neostore.nodestore.db
```

A node in Neo4j is very light.

It doesn't store all its data inside itself.

A node contains:

* a service flag: is the record in use?
* a pointer to its first relationship
* a pointer to its first property

Simplified:

```text
Node
 ├── in_use
 ├── first_relationship_id
 └── first_property_id
```

An example from our task:

```cypher
(:Zone {zone_id: 48})
```

This node doesn't store the whole list of routes directly, as an array.
It has a pointer to the first relationship, and from there Neo4j follows the chain of relationships.

---

## 4. The relationship store

The file:

```text
neostore.relationshipstore.db
```

The relationship is the main strength of Neo4j.

A relationship stores:

* the ID of the start node
* the ID of the end node
* the type of the relationship
* pointers to the previous and next relationships for both nodes
* a pointer to the properties of the relationship

Simplified:

```text
Relationship
 ├── start_node_id
 ├── end_node_id
 ├── relationship_type
 ├── start_prev_rel
 ├── start_next_rel
 ├── end_prev_rel
 ├── end_next_rel
 └── first_property_id
```

In our example:

```cypher
(:Zone {zone_id: 48})-[:CONNECTED_TO {
    freq: 120,
    avg_cost: 18.5,
    avg_dist: 3.2,
    weight: 0.0083
}]->(:Zone {zone_id: 161})
```

Here the relationship itself is more than a "line".

It is a full object with its own properties:

* how many trips there were between the zones
* the average cost
* the average distance
* a weight for an algorithm

---

## 5. A doubly linked list of relationships

Relationships in Neo4j are organized as a **doubly linked list**.

This means that a relationship knows:

* the previous relationship
* the next relationship

It knows them both for the start node and for the end node.

Simplified:

```text
Zone 48
  |
  v
REL 1 <-> REL 2 <-> REL 3 <-> REL 4
  |       |        |        |
Zone 90  Zone 161 Zone 230 Zone 239
```

That is why Neo4j quickly answers queries like this one:

```cypher
MATCH (:Zone {zone_id: 48})-[:CONNECTED_TO]->(z:Zone)
RETURN z
```

The database doesn't scan all the routes.

It takes node `48`, goes to the first relationship and then follows the chain of relationships.

---

## 6. The property store

The file:

```text
neostore.propertystore.db
```

Properties are stored separately from nodes and relationships.

For example:

```cypher
(:Zone {zone_id: 48})
```

or:

```cypher
[:CONNECTED_TO {freq: 120, avg_cost: 18.5}]
```

In Neo4j, properties are key-value pairs.

Simplified:

```text
Property
 ├── key
 ├── value
 └── next_property_id
```

Small values can be stored right in the property block.

Long strings or arrays can be moved to separate dynamic stores.

---

## 7. How a graph traversal runs

When we write:

```cypher
MATCH p = (:Zone {zone_id: 48})-[:CONNECTED_TO*1..3]->(:Zone)
RETURN p
```

Neo4j doesn't run a table JOIN. It traverses the graph.

The simplified process:

```text
1. Find the node Zone 48
2. Take the pointer to the first relationship
3. Follow CONNECTED_TO
4. Get the neighbouring Zone
5. Repeat down to depth 3
```

This is a traversal.

---

## 8. The memory architecture of Neo4j

Neo4j runs on the JVM (Java Virtual Machine), so its memory is divided into several levels.

### 8.1 Page cache

The page cache keeps the graph files from disk in memory.

So nodes, relationships and properties that are used often can be read from memory instead of from disk.

```text
Disk Store → Page Cache → Query Engine
```

This is critical for performance.

---

### 8.2 JVM heap

The JVM heap is used for:

* the objects of a query
* running Cypher
* transactions
* temporary results
* query planning

If a query returns too much data, the heap can be overloaded.

---

### 8.3 Off-heap memory

Off-heap memory is used outside the JVM heap.

It helps to reduce the pressure on the garbage collector, and it's used for internal structures and caching.

---

## 9. The query engine

When we run a Cypher query:

```cypher
MATCH (z:Zone)-[:CONNECTED_TO]->(n:Zone)
RETURN z, n
```

Neo4j goes through several stages:

```text
Cypher Query
    ↓
Parser
    ↓
Logical Plan
    ↓
Query Optimizer
    ↓
Physical Execution Plan
    ↓
Graph Traversal
    ↓
Result
```

Neo4j decides:

* which node to start from
* whether to use an index
* in which direction to traverse
* how to limit the number of results
* how to run the aggregation

---

## 10. Indexes in Neo4j

Neo4j doesn't use an index for each step between neighbours.

But indexes are needed to find the start node quickly.

For example:

```cypher
MATCH (z:Zone {zone_id: 48})
RETURN z
```

This needs a constraint or an index:

```cypher
CREATE CONSTRAINT zone_id IF NOT EXISTS
FOR (z:Zone)
REQUIRE z.zone_id IS UNIQUE;
```

Once the start node is found, Neo4j goes on along the relationships.

So:

```text
Index → find the start
Traversal → follow the relationships
```

---

## 11. Transactions and ACID

Neo4j supports ACID:

* Atomicity: a transaction runs completely or not at all
* Consistency: the graph stays in a correct state
* Isolation: parallel transactions don't break each other
* Durability: after a commit the data doesn't disappear

Before it changes the graph files, Neo4j writes the information to the transaction log.

```text
Write Query
    ↓
Commit
    ↓
Transaction Log (on disk)
    ↓
Graph Store
```

---

## 12. The architecture of our taxi graph

On this page we model NYC Taxi as a graph.

### Nodes

```cypher
(:Zone {zone_id: 48})
```

Each taxi zone is a node.

---

### Relationships

```cypher
(:Zone)-[:CONNECTED_TO]->(:Zone)
```

A relationship means:

> there really were trips between these zones.

---

### The properties of a relationship

```text
freq      = the number of trips
avg_cost  = the average cost
avg_dist  = the average distance
weight    = a weight for algorithms
```

---

## 13. The schema of the graph

```text
(:Zone {zone_id: 48})
      |
      | CONNECTED_TO
      | freq: 120
      | avg_cost: 18.5
      | avg_dist: 3.2
      v
(:Zone {zone_id: 161})
```

---

## 14. Why this is a graph problem

The task of taxi dispatch:

> take a pickup zone and find the best available car.

This is not just sorting a list.

It is a question about connections:

* which zones are close to each other
* which zones are often connected
* which routes are cheaper
* which routes are faster
* where the drivers are now

A graph lets you think in terms of a network, not of rows.

---

# Practical Cypher queries for Neo4j Browser

---

## Query 1. See the basic graph

```cypher
MATCH p = (:Zone)-[:CONNECTED_TO]->(:Zone)
RETURN p
LIMIT 50
```

### What it shows

This query shows the first 50 relationships between zones.

It is here for the first visual impression:

> the data is a network, not a table.

In Neo4j Browser, open the `Graph` tab. You'll see the `Zone` nodes and the `CONNECTED_TO` arrows.

---

## Query 2. Show one central zone and its neighbours

```cypher
MATCH p = (:Zone {zone_id: 48})-[:CONNECTED_TO]->(:Zone)
RETURN p
LIMIT 40
```

### What it shows

It shows up to 40 directions of travel from one zone, `48`.

Zone `48` becomes the centre of a local graph.

This is a good way to explain that:

> one node can be the entry point to a whole network.

---

## Query 3. Find the busiest zones

```cypher
MATCH (z:Zone)-[r:CONNECTED_TO]->()
RETURN z, COUNT(r) AS outgoing_connections, SUM(r.freq) AS total_trips
ORDER BY total_trips DESC
LIMIT 10
```

### What it shows

This query finds the zones that the most trips started from.

Here you can see that a graph is good for more than pictures: you can also analyse it with numbers.

The idea:

> the more connections and trips a zone has, the more important it is as a transport hub.

---

## Query 4. The most popular routes

```cypher
MATCH p = (a:Zone)-[r:CONNECTED_TO]->(b:Zone)
RETURN p, r.freq AS trips, r.avg_cost AS avg_cost, r.avg_dist AS avg_dist
ORDER BY r.freq DESC
LIMIT 15
```

### What it shows

This query shows the busiest corridors between zones.

It is no longer just a graph of the structure. It is a graph of how heavy the traffic is.

Here you can explain that:

> an edge in a graph can have a weight, a strength, a cost and a meaning.

---

## Query 5. The logic of BFS: zones 1–2 steps from the pickup zone

```cypher
MATCH p = (:Zone {zone_id: 48})-[:CONNECTED_TO*1..2]->(:Zone)
RETURN p
LIMIT 60
```

### What it shows

This query shows a search wave that starts from zone `48`.

* `*1..2` means: follow from 1 to 2 relationships
* it is similar to BFS: the query covers the same zones as BFS to depth 2
* 1 relationship: the direct neighbours
* 2 relationships: the neighbours of the neighbours
* unlike BFS, Cypher returns all such paths, and without `ORDER BY` it doesn't guarantee their order

An idea for the explanation:

> BFS is a wave that spreads through a graph.

---

## Query 6. A weighted route: the idea of the cheapest path

```cypher
MATCH p = (:Zone {zone_id: 48})-[rels:CONNECTED_TO*1..3]->(z:Zone)
WITH z, p,
     REDUCE(cost = 0.0, r IN rels | cost + r.avg_cost) AS total_cost
RETURN p, ROUND(total_cost, 2) AS total_cost
ORDER BY total_cost ASC
LIMIT 10
```

### What it shows

This query looks for routes of up to 3 steps and counts their total cost.

It shows the idea behind Dijkstra's algorithm:

> not all routes are equal: every path has a cost.

---

## Query 7. Show routes with labels

```cypher
MATCH p = (a:Zone {zone_id: 48})-[r:CONNECTED_TO]->(b:Zone)
RETURN 
    a.zone_id AS from_zone,
    b.zone_id AS to_zone,
    r.freq AS trips,
    r.avg_cost AS avg_cost,
    r.avg_dist AS avg_dist
ORDER BY r.freq DESC
LIMIT 15
```

### What it shows

This is the table version of the graph from Query 2: routes from zone `48`, sorted by the number of trips.

```text
Graph view → intuition
Table view → analysis
```

---

# The final idea


You don't need Neo4j because it is a "fashionable database".

You need Neo4j when the main question sounds like this:

> not "where is the data?" but "how is it connected?"

In the task of taxi dispatch this means:

```text
pickup zone
    ↓
neighbouring zones
    ↓
available drivers
    ↓
the best route
    ↓
the dispatcher's decision
```

A graph turns data from a table into a system.

___

## Next

Anna now knows why Neo4j follows connections without `JOIN`, and she can go back to the story. After the graph of zones, the drivers of "Smachno + Taxi" ask for help with their schedule: [Greedy algorithm in Python: interval scheduling example](16_greedy_dp_scheduling.ipynb). If you have finished this part, go to [Python data structures and algorithms: practice problems](../practice/06_algorithms/index.md).

[Graph lab](https://nikoriak.dev/python-fundamentals/en/06_algorithms/15_graphs_lab/) · [Diagrams](https://nikoriak.dev/python-fundamentals/en/06_algorithms/diagrams/graphs/) · [Українська](https://nikoriak.dev/python-fundamentals/06_algorithms/neo4j/)
