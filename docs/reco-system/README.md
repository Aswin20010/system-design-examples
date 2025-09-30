# E-Commerce Recommendation – Design

## Goals
- Homepage top-N, PDP "related items", cart "you may also like"
- Latency < 100ms P99 online, freshness ≤ 1h for online features
- Offline training daily; online serving scalable

## Architecture
Offline:
  Events → Data Lake → Feature Engineering → Train Model (e.g., LightFM/MatrixFactorization) → export artifacts to Model Registry/Blob
Online:
  Request → Feature Store (user/item recency, popularity) + Model Scorer → Cache → Response

## Storage
- Feature Store: Redis / DynamoDB style
- Model Artifacts: S3/GCS
- Logs: Kafka → Lake

## A/B Testing
- Traffic split by header/cookie; metrics: CTR, add-to-cart, GMV.

## Cold-Start
- Item-item cosine over content features; popular items fallback.

## Failure Modes
- Feature store down → return popularity-only recs.
- Model missing → fallback to heuristic.

## Diagram (text)
Client → API → (Feature Store + Model Scorer) → Cache; Offline pipeline writes features+model periodically.
