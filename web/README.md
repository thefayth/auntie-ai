# Auntie AI hosted studio

Sites-compatible React/Vinext implementation of the Auntie AI browser studio.

## Run

```bash
npm ci
npm run dev
```

## Verify

```bash
npm test
```

The current public release also includes the dependency-free `../site/` build as a GitHub Pages and local-preview fallback. Both use the same three contrast fixtures, office model, asset taxonomy, and export contract.

## Hosting

`.openai/hosting.json` is intentionally committed without secrets. The Sites project ID is added there when the hosted project is created. No database, object storage, authentication, or runtime environment variables are required for the public sandbox.
