# Vercel Project Settings

Create one Vercel project for the dashboard.

Recommended settings:

```text
Root Directory: platform/apps/dashboard
Framework Preset: Next.js
Install Command: npm install
Build Command: npm run build
Output Directory: .next
Node Version: 22.x or platform default
```

Environment variables:

```text
NEXT_PUBLIC_API_BASE_URL=https://<railway-api-domain>
NEXT_PUBLIC_WS_URL=wss://<railway-api-domain>/ws/intelligence
```

Vercel documentation notes used:

- Vercel supports monorepo project root configuration.
- Vercel project settings include rootDirectory, buildCommand,
  installCommand, outputDirectory, and environment variables.
- `vercel dev` can run the local Vercel environment.

