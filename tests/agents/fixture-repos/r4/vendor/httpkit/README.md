# httpkit

A small HTTP client.

## Retries

Failed requests are retried up to 3 times with exponential backoff. Set `retries=` on the client to change this.
