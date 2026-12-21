# Security

Use the Security tab for private reporting when enabled, or request a private channel from the maintainer. Include the affected commit, runtime and a minimal synthetic example. Remove credentials, customer data and logs with identifiers.

## Deployment boundaries

Use an isolated fixture database. Seeding appends missing records and never clears unrelated rows. Smaller reruns leave existing data in place.
