# Deploy to AWS Amplify

## This app works in Demo Mode when deployed - no backend needed!

**Demo login:** `teacher1` or `student1` with password `password123`

## Deploy Steps

1. Go to [AWS Amplify Console](https://console.aws.amazon.com/amplify/)
2. **New app** → **Host web app** → **GitHub**
3. Select repo: `anandsaikonde29/brightsteps-edtech`, branch: `main`
4. Amplify auto-detects `amplify.yml` - build will use it
5. **Save and deploy**

## After First Deploy - Add SPA Redirect

For client-side routing (/dashboard, /quiz/1 etc):

1. In Amplify Console → Your app → **Hosting** → **Redirects and rewrites**
2. Add rule:
   - **Source:** `</^[^.]+$|\.(?!(css|gif|ico|jpg|js|png|txt|svg|woff|ttf|map|json)$)([^.]+$)/>`
   - **Target:** `/index.html`
   - **Type:** `200 (Rewrite)`
3. Save

## Build Output

- **Base directory:** `frontend`
- **Build command:** `npm ci && npm run build`
- **Output:** `frontend/dist`
- **App root:** `/`

## Demo Mode

When no backend URL is configured, the app runs in demo mode with mock data. No setup required.
