# From Python adjacency lists to Neo4j

Anna wants to reuse the taxi network across several reports. Which parts of her Python graph should become nodes, relationships and properties?

Use a node for each zone, a directed ROAD relationship for each connection and minutes as a relationship property. The following read-only Cypher queries assume the three sample roads already exist in a Neo4j database with unique Zone codes. A to C takes 12 minutes, A to B takes 4 and B to C takes 5.

## Inspect the outgoing roads

```cypher
MATCH (a:Zone {code: 'A'})-[r:ROAD]->(b:Zone)
RETURN b.code AS destination, r.minutes AS minutes
ORDER BY minutes
```

The expected rows are B with 4 and C with 12. Would a query that ignores direction invent a return journey?

## Compare routes up to two hops

```cypher
MATCH p = (:Zone {code: 'A'})-[:ROAD*1..2]->(:Zone {code: 'C'})
RETURN [z IN nodes(p) | z.code] AS route,
       reduce(t = 0, r IN relationships(p) | t + r.minutes) AS minutes
ORDER BY minutes
```

The two-hop path costs 9. This query enumerates paths within a fixed limit. It can miss a faster path with three edges. A minimum-hop search also answers a different question from a minimum-time search.

**Try it.** Sketch a three-edge route costing 6. Predict which results would change in the [Python graph lab](15_graphs_lab.ipynb) and which would stay the same in the bounded query.
