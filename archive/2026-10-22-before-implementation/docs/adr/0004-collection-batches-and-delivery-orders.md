# Separate collection jobs from recipient-specific delivery orders

The project owner clarified that one sender pickup can contain orders for several customers, identified and distributed at the warehouse, with departure on different days and drivers. We will preserve a parent collection job/batch and link its goods to separate recipient-specific delivery orders rather than treat the pickup as one final customer order. Warehouse holding is a normal scheduled stage; quantity reconciliation, unknown allocations and each child's remaining obligations stay explicit.
