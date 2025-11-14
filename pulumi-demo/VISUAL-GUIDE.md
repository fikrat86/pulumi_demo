# 🗺️ Lab 7 Visual Overview

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         GitHub Repository                        │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  Code Files:                                               │ │
│  │  • __main__.py (Infrastructure Code)                       │ │
│  │  • website/ (HTML, CSS, JS)                                │ │
│  │  • .github/workflows/ (CI/CD Pipelines)                    │ │
│  └────────────────────────────────────────────────────────────┘ │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ git push
                            ▼
         ┌──────────────────────────────────────────┐
         │       GitHub Actions (CI/CD)              │
         │  ┌────────────────────────────────────┐  │
         │  │  Workflow 1: Deploy                │  │
         │  │  • Checkout code                   │  │
         │  │  • Setup Python                    │  │
         │  │  • Install dependencies            │  │
         │  │  • Configure AWS (Keys)            │  │
         │  │  • Run: pulumi up                  │  │
         │  └────────────────────────────────────┘  │
         │  ┌────────────────────────────────────┐  │
         │  │  Workflow 2: Deploy with OIDC      │  │
         │  │  • Checkout code                   │  │
         │  │  • Setup Python                    │  │
         │  │  • Configure AWS (OIDC)            │  │
         │  │  • Run: pulumi up                  │  │
         │  └────────────────────────────────────┘  │
         │  ┌────────────────────────────────────┐  │
         │  │  Workflow 3: Destroy               │  │
         │  │  • Confirm destruction             │  │
         │  │  • Checkout code                   │  │
         │  │  • Run: pulumi destroy             │  │
         │  └────────────────────────────────────┘  │
         └──────────────┬───────────────────────────┘
                        │
                        │ Authentication
                        │
         ┌──────────────┴───────────────┬────────────────┐
         │                              │                │
         │ Option A: Access Keys        │ Option B: OIDC │
         ▼                              ▼                │
┌─────────────────────┐      ┌────────────────────────┐  │
│   AWS IAM User      │      │  AWS OIDC Provider     │  │
│  - Access Key ID    │      │  - GitHub Trust        │  │
│  - Secret Key       │      │  - IAM Role            │  │
└──────────┬──────────┘      └───────────┬────────────┘  │
           │                             │               │
           └─────────────┬───────────────┘               │
                         │                               │
                         │                               │
            ┌────────────▼──────────────┐                │
            │   Pulumi Cloud            │                │
            │  ┌──────────────────────┐ │                │
            │  │  Stack: dev          │ │                │
            │  │  • State Management  │ │                │
            │  │  • Resource Tracking │ │                │
            │  │  • Outputs           │ │                │
            │  └──────────────────────┘ │                │
            │  ┌──────────────────────┐ │                │
            │  │  ESC Environment     │ │◄───────────────┘
            │  │  • aws-dev-oidc      │ │  (For OIDC)
            │  │  • AWS Credentials   │ │
            │  │  • Config Values     │ │
            │  └──────────────────────┘ │
            └────────────┬───────────────┘
                         │
                         │ Deploy Resources
                         ▼
         ┌───────────────────────────────────────┐
         │            AWS Cloud                  │
         │  ┌────────────────────────────────┐   │
         │  │        S3 Bucket               │   │
         │  │  • index.html                  │   │
         │  │  • error.html                  │   │
         │  │  • styles.css                  │   │
         │  │  • script.js                   │   │
         │  │  • Bucket Policy               │   │
         │  │  • Ownership Controls          │   │
         │  └────────┬───────────────────────┘   │
         │           │                            │
         │           │ Origin                     │
         │           ▼                            │
         │  ┌────────────────────────────────┐   │
         │  │    CloudFront Distribution     │   │
         │  │  • Global CDN                  │   │
         │  │  • HTTPS Enabled               │   │
         │  │  • Origin Access Identity      │   │
         │  │  • Error Pages Configured      │   │
         │  │  • Caching Rules               │   │
         │  └────────┬───────────────────────┘   │
         └───────────┼────────────────────────────┘
                     │
                     │ HTTPS
                     ▼
         ┌────────────────────────────┐
         │     End Users              │
         │  • https://d1234.cloud...  │
         │  • Fast global delivery    │
         │  • Secure connection       │
         └────────────────────────────┘
```

---

## Workflow Flow Diagrams

### 1. Standard Deployment Workflow

```
Developer                GitHub                  Pulumi           AWS
    │                       │                      │              │
    │  git push             │                      │              │
    ├──────────────────────►│                      │              │
    │                       │                      │              │
    │                       │  Trigger Workflow    │              │
    │                       ├─────────────────────►│              │
    │                       │                      │              │
    │                       │      pulumi up       │              │
    │                       │      ────────────────┤              │
    │                       │                      │  Create S3   │
    │                       │                      ├─────────────►│
    │                       │                      │              │
    │                       │                      │  Create CDN  │
    │                       │                      ├─────────────►│
    │                       │                      │              │
    │                       │  ✓ Success           │              │
    │                       │◄─────────────────────┤              │
    │                       │                      │              │
    │  View Results         │                      │              │
    │◄──────────────────────┤                      │              │
    │                       │                      │              │
```

### 2. OIDC Deployment Workflow

```
GitHub Actions          AWS OIDC              Pulumi ESC         AWS
    │                      │                      │              │
    │  Request Token       │                      │              │
    ├─────────────────────►│                      │              │
    │                      │                      │              │
    │  ◄──JWT Token────────┤                      │              │
    │                      │                      │              │
    │  Assume Role         │                      │              │
    ├─────────────────────►│                      │              │
    │                      │                      │              │
    │  ◄──Temp Creds───────┤                      │              │
    │                      │                      │              │
    │  Get Environment                            │              │
    ├────────────────────────────────────────────►│              │
    │                      │                      │              │
    │  ◄──AWS Creds + Config──────────────────────┤              │
    │                      │                      │              │
    │  Deploy Resources                                          │
    ├────────────────────────────────────────────────────────────►
    │                      │                      │              │
    │  ◄──Resources Created────────────────────────────────────────
    │                      │                      │              │
    │  ✓ Success (No long-lived credentials used!)              │
    │                      │                      │              │
```

### 3. Destruction Workflow

```
Developer            GitHub Actions          Pulumi           AWS
    │                      │                    │             │
    │  Trigger Destroy     │                    │             │
    │  (Type "destroy")    │                    │             │
    ├─────────────────────►│                    │             │
    │                      │                    │             │
    │                      │  Validate Input    │             │
    │                      ├───────────────────►│             │
    │                      │                    │             │
    │                      │  pulumi destroy    │             │
    │                      │  ──────────────────┤             │
    │                      │                    │  Delete CDN │
    │                      │                    ├────────────►│
    │                      │                    │             │
    │                      │                    │  Delete S3  │
    │                      │                    ├────────────►│
    │                      │                    │             │
    │                      │  ✓ Destroyed       │             │
    │                      │◄───────────────────┤             │
    │                      │                    │             │
    │  Confirmation        │                    │             │
    │◄─────────────────────┤                    │             │
    │                      │                    │             │
```

---

## Resource Hierarchy

```
Pulumi Stack: static-website-s3-cloudfront/dev
│
├── aws:s3/bucket:Bucket (website-bucket)
│   ├── Properties:
│   │   ├── website.indexDocument: "index.html"
│   │   └── website.errorDocument: "error.html"
│   │
│   ├── aws:s3/bucketOwnershipControls (ownership-controls)
│   │   └── rule.objectOwnership: "BucketOwnerPreferred"
│   │
│   ├── aws:s3/bucketPublicAccessBlock (public-access-block)
│   │   ├── blockPublicAcls: false
│   │   └── blockPublicPolicy: false
│   │
│   ├── aws:s3/bucketPolicy (bucket-policy)
│   │   └── Allows CloudFront OAI access
│   │
│   └── aws:s3/bucketObject (website-*)
│       ├── index.html
│       ├── error.html
│       ├── styles.css
│       └── script.js
│
├── aws:cloudfront/originAccessIdentity (website-oai)
│   └── comment: "OAI for static website"
│
└── aws:cloudfront/distribution (website-cdn)
    ├── enabled: true
    ├── defaultRootObject: "index.html"
    ├── origins:
    │   └── S3 with OAI
    ├── defaultCacheBehavior:
    │   ├── viewerProtocolPolicy: "redirect-to-https"
    │   └── compress: true
    └── customErrorResponses:
        └── 404 → /error.html
```

---

## Data Flow Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│                    User Request Flow                              │
└──────────────────────────────────────────────────────────────────┘

   User Browser
        │
        │  1. Request: https://d123abc.cloudfront.net
        ▼
   ┌─────────────────────────┐
   │  CloudFront Edge        │
   │  (Global CDN)           │
   └───────────┬─────────────┘
               │
               │  2. Cache Check
               │
        ┌──────┴───────┐
        │              │
    Cache HIT      Cache MISS
        │              │
        │              │  3. Origin Request
        │              ▼
        │         ┌────────────────┐
        │         │  S3 Bucket     │
        │         │  (Origin)      │
        │         └────────┬───────┘
        │                  │
        │                  │  4. Return Content
        │                  ▼
        │         ┌────────────────┐
        │         │  CloudFront    │
        │         │  (Cache)       │
        │         └────────┬───────┘
        │                  │
        └────────┬─────────┘
                 │
                 │  5. Serve to User (HTTPS)
                 ▼
          ┌──────────────┐
          │ User Browser │
          │ • HTML       │
          │ • CSS        │
          │ • JavaScript │
          └──────────────┘
```

---

## Security Model

```
┌────────────────────────────────────────────────────────────┐
│                  Security Layers                            │
└────────────────────────────────────────────────────────────┘

Layer 1: GitHub Repository Security
├── GitHub Secrets (Encrypted at rest)
│   ├── PULUMI_ACCESS_TOKEN
│   ├── AWS_ACCESS_KEY_ID
│   └── AWS_SECRET_ACCESS_KEY
└── Repository Access Controls
    └── Branch Protection (optional)

Layer 2: OIDC Authentication (No Long-lived Credentials)
├── GitHub OIDC Provider
│   └── Temporary JWT Token
├── AWS OIDC Provider
│   └── Trust Relationship
└── IAM Role
    ├── Assume Role with Web Identity
    └── Temporary Credentials (1 hour)

Layer 3: Pulumi ESC
├── Environment: aws-dev-oidc
├── Encrypted Secret Storage
└── Dynamic Credential Generation

Layer 4: AWS IAM Permissions
├── Least Privilege Principle
├── S3 Access
└── CloudFront Access

Layer 5: Resource Security
├── S3 Bucket
│   ├── No public access (direct)
│   └── Access via CloudFront OAI only
└── CloudFront Distribution
    ├── HTTPS Only
    └── Origin Access Identity
```

---

## CI/CD Pipeline States

```
┌────────────────────────────────────────────────────────────┐
│              Pipeline State Machine                         │
└────────────────────────────────────────────────────────────┘

    [Code Change]
         │
         │ git push
         ▼
    ┌─────────┐
    │ Pending │
    └────┬────┘
         │
         │ Trigger
         ▼
    ┌─────────┐         ┌─────────┐
    │ Running │───X────►│ Failed  │
    └────┬────┘         └─────────┘
         │                    │
         │ All steps pass     │ Retry or Fix
         ▼                    │
    ┌─────────┐               │
    │ Success │◄──────────────┘
    └────┬────┘
         │
         │ Deploy complete
         ▼
   [Infrastructure Live]
         │
         │ Trigger destroy
         ▼
    ┌──────────┐
    │ Confirm  │
    └────┬─────┘
         │
         │ Type "destroy"
         ▼
    ┌──────────┐
    │Destroying│
    └────┬─────┘
         │
         │ Resources removed
         ▼
    ┌─────────┐
    │ Cleaned │
    └─────────┘
```

---

## Screenshot Capture Points

```
┌─────────────────────────────────────────────────────────────┐
│            Where to Capture Each Screenshot                  │
└─────────────────────────────────────────────────────────────┘

Screenshot a (5 marks): Pulumi Dashboard
┌──────────────────────────────────┐
│ https://app.pulumi.com/          │
│ ├── Organization                 │
│ ├── Stack: dev                   │
│ │   ├── Resources (List)         │ ◄── Capture Here
│ │   ├── Outputs (Values)         │
│ │   └── Activity (Updates)       │
└──────────────────────────────────┘

Screenshot b (5 marks): GitHub Actions Deploy
┌──────────────────────────────────┐
│ GitHub → Actions Tab             │
│ ├── Deploy to AWS Workflow       │
│ │   ├── ✓ All Steps              │
│ │   ├── Deploy with Pulumi       │ ◄── Expand & Capture
│ │   └── Display Outputs          │
└──────────────────────────────────┘

Screenshot c (10 marks): GitHub Actions Destroy
┌──────────────────────────────────┐
│ GitHub → Actions Tab             │
│ ├── Destroy Infrastructure       │
│ │   ├── ✓ Validate               │
│ │   ├── ✓ Destroy with Pulumi    │ ◄── Capture All
│ │   └── ✓ Confirm                │
└──────────────────────────────────┘

Screenshot d (20 marks): OIDC Evidence (Multiple)
┌──────────────────────────────────┐
│ d1: Pulumi ESC Environment       │
│ ├── Settings → Environments      │
│ └── aws-dev-oidc Config          │ ◄── Capture
├──────────────────────────────────┤
│ d2: AWS IAM Role                 │
│ ├── IAM → Roles                  │
│ └── GitHubActionsRole            │ ◄── Capture Trust Policy
├──────────────────────────────────┤
│ d3: OIDC Workflow Success        │
│ ├── GitHub Actions               │
│ └── Deploy with OIDC Run         │ ◄── Capture Identity
├──────────────────────────────────┤
│ d4: Resources Deployed           │
│ └── Pulumi Dashboard             │ ◄── Capture Resources
└──────────────────────────────────┘
```

---

## File Dependency Graph

```
Pulumi.yaml (Project Config)
    │
    ├──► __main__.py (Infrastructure Code)
    │        │
    │        ├──► website/index.html
    │        ├──► website/error.html
    │        ├──► website/styles.css
    │        └──► website/script.js
    │
    └──► requirements.txt (Python Deps)

.github/workflows/
    ├──► deploy.yml
    │        └──► Uses: AWS Keys
    │
    ├──► deploy-oidc.yml
    │        ├──► Uses: OIDC
    │        └──► Requires: esc-environment.yaml
    │
    └──► destroy.yml
             └──► Uses: AWS Keys

esc-environment.yaml
    └──► Configured in: Pulumi Cloud

Documentation:
    ├──► README.md (Main docs)
    ├──► SETUP.md (Setup guide)
    ├──► AWS-OIDC-SETUP.md (OIDC guide)
    ├──► QUICK-REFERENCE.md (Commands)
    ├──► CHECKLIST.md (Progress tracking)
    └──► PROJECT-SUMMARY.md (Overview)
```

---

## Technology Stack

```
┌────────────────────────────────────────────────────────┐
│                 Technology Layers                       │
└────────────────────────────────────────────────────────┘

Frontend Layer:
    ├── HTML5
    ├── CSS3
    └── JavaScript (ES6+)

Infrastructure Layer:
    ├── Pulumi (Python SDK)
    └── AWS Resources:
        ├── S3 (Storage)
        └── CloudFront (CDN)

CI/CD Layer:
    └── GitHub Actions
        ├── Workflow: YAML
        └── Runners: Ubuntu

Security Layer:
    ├── AWS IAM
    ├── OIDC
    └── Pulumi ESC

Language/Runtime:
    ├── Python 3.11+
    └── Node.js (GitHub Actions)

Version Control:
    └── Git / GitHub

Cloud Platforms:
    ├── AWS (Infrastructure)
    ├── Pulumi Cloud (State)
    └── GitHub (Code + CI/CD)
```

---

## Success Metrics

```
┌────────────────────────────────────────────────────────┐
│           Lab Completion Metrics                        │
└────────────────────────────────────────────────────────┘

✓ Infrastructure Deployed
  ├── S3 Bucket: Created
  ├── CloudFront: Active
  └── Website: Accessible

✓ CI/CD Pipelines
  ├── Deploy: ✓ Passing
  ├── Destroy: ✓ Passing
  └── OIDC: ✓ Passing

✓ Security
  ├── HTTPS: Enabled
  ├── OIDC: Configured
  └── No Public S3 Access

✓ Documentation
  ├── Screenshots: 4 sets captured
  ├── Code: Committed to GitHub
  └── Evidence: Complete

✓ Cleanup
  └── Resources: Destroyed
```

---

**Use this visual guide alongside the other documentation for a complete understanding of the lab!**
