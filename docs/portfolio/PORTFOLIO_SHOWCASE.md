# Multi-provider chat gateway

The [public overview](https://chatbot-ai-system.vercel.app/) is a static site.
The [evaluation page](https://chatbot-ai-system.vercel.app/evals/) displays historical
measurements from a local run. No live provider is called when viewing either page.

## What the evaluation shows

- **Failure handling.** The primary failure was simulated before the primary request.
  The fallback provider returned real responses. This exercise cannot establish uptime.
- **Cache quality.** Similar questions can have different answers. Inspect false positives,
  precision and recall before choosing a matching threshold.
- **Streaming.** The recorded checks validate the order and metadata of server-sent events.
  Response timing depends on the local environment and provider.

## Explore the implementation

- [Recorded run and limitations](../../README.md#read-the-recorded-evidence)
- [Provider failover policy](../adr/0003-provider-failover-policy.md)
- [Cache matching](../adr/0007-semantic-cache-on-the-demo-path.md)
- [Static publication design](../adr/0008-static-public-evidence.md)
- [Run the optional gateway locally](../LOCAL_DEVELOPMENT.md)

Local requests to external providers may incur charges.
