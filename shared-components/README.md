# Shared engineering components

## [StoryScout LLM Client](https://github.com/tuachotu/storyscout-llm-client)

Use this TypeScript library to generate plain text or JSON that follows a supplied schema.
Applications choose the prompts, schemas and models. The provider-neutral `LlmClient`
interface lets them call the OpenAI Responses API through an adapter that translates
requests, normalizes errors and returns available request IDs and token counts.

**Current consumer** — StoryScout Editor uses the client today.

**Planned consumer** — The general-purpose AI agent is expected to use the client.

### Releases and compatibility

Pin [v1.0.0](https://github.com/tuachotu/storyscout-llm-client/releases/tag/v1.0.0)
for a reproducible checkout. The `main` branch tracks the latest stable release.
The client follows semantic versioning. Patch releases fix bugs, minor releases
add backward-compatible features and major releases signal breaking changes.
