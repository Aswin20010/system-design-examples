# URL Shortener – Design

## Requirements
```
- Create short code for a long URL
- 302 redirect from /r/{code} → long URL
- TTL optional; custom alias optional
- 99.9% availability, P99 redirect < 50ms, 1k rps write, 20k rps read
- Prevent abuse (rate limit, malware blocklist)
```

## API
```
- `POST /shorten {url, alias?}` → `{code, short_url}`
- `GET /r/{code}` → 302 redirect
- `GET /healthz`
```

## Storage
```
- Primary: Key-Value (code → long_url, metadata). Choices: Redis for cache, MongoDB/Postgres for persistence.
- Code generation:
  - KGS (Key-Generation Service) issuing unique IDs; encode base62
  - or snowflake-style 64-bit IDs: [timestamp|worker|seq] → base62
```

## Caching
```
- 80–95% redirects served from Redis. Write-through on create; cache TTL ~7d.
```

## Consistency
```
- Redirect tolerant of eventual consistency; writes ACKed on primary + async replicate.
```

## Partitioning
```
- Hash(code) → N shards. Hot keys mitigated by alias salting and CDN.
```

## Rate Limiting
```
- Token bucket per IP/API key in Redis.
```

## Capacity (back-of-envelope)
```
- 20k rps read, 1k rps write, avg item 200B → ~4MB/s write. 1B URLs ≈ 200GB raw + indexes.
```

## Failure Modes
```
- Cache fail → fall back to DB; enable circuit breaker.
- DB shard down → 5xx for create; redirects served from cache.
- KGS unavailable → serve from reserve range; alert.
```

## Diagram (text)
```
Client → [API] → [Cache (Redis)] → [DB Cluster]; [KGS] connects to API for IDs; [CDN] fronting /r/*.
```