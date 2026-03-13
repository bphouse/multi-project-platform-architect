# Anti-Patterns

Avoid the following:

1. one giant next.js app containing all tools
2. one backend service per small tool by default
3. one container per small tool by default
4. putting tool-specific business flows into shared packages
5. using the portal as the implementation host for all tool logic
6. a bff with no modular ownership boundaries
7. uncontrolled ai or llm integrations across many tools
8. defaulting to ssr for pages that could be static
9. inconsistent route naming across apps
10. introducing heavy runtime patterns where static delivery is sufficient
