# Keep incident state outside the model conversation

Recovery can pause for driver replies or dispatcher approval and later resume, possibly in a new model invocation. We will store authoritative incident state and an event timeline in durable storage rather than relying on conversation history. This makes approvals, retries, assignments, and custody transitions resumable and auditable; model context remains an aid to reasoning, not the source of authority.
