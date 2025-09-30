# Chat Service – Design

## Requirements
- 1:1 and group chats, typing/presence, message history
- At-least-once delivery, ordering within a conversation
- WebSocket API; 99.9% avail, P99 send < 150ms at 10k concurrent conns/gateway

## High-level Arch
Clients ⇄ WebSocket Gateways (state: session, presence)
             ↓
        Kafka (topic per conv, partition by conversationId)
             ↓
   Message Service (persist to DB, fanout)
             ↓
  Storage: MongoDB (messages), Redis (presence, last-seen)

## API (simplified)
- WS `/ws` – auth token; events: `send`, `deliver`, `ack`, `presence`
- REST `/conversations/{id}/history?before=` – paginate past msgs

## Ordering & Delivery
- Partition by conversation ⇒ per-conv ordering.
- At-least-once via producer retries + consumer idempotency (msgId).

## Scale
- Gateways stateless behind LB; sticky by conn.
- Presence map in Redis pub/sub; fanout to shard-owning gateways.

## Failures
- Gateway crash → clients reconnect; resume with lastAckedId.
- Kafka partition outage → buffer writes in gateway; backpressure.

## Diagram (text)
Clients ⇄ [GW xN] ⇄ Kafka ⇄ MsgSvc ⇄ MongoDB
                      ↘ Redis (presence)
