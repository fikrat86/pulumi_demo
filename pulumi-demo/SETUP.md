# Setup Instructions for Pulumi Lab

## Quick Setup Guide

### 1. Install Prerequisites

**Windows (PowerShell):**
```powershell
# Install Python (if not installed)
winget install Python.Python.3.11

# Install Pulumi
choco install pulumi
# OR download from https://www.pulumi.com/docs/get-started/install/

# Install AWS CLI
winget install Amazon.AWSCLI
```

**macOS:**
```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.11

# Install Pulumi
brew install pulumi

# Install AWS CLI
brew install awscli
```

**Linux:**
```bash
# Install Pulumi
curl -fsSL https://get.pulumi.com | sh

# Install AWS CLI
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

### 2. Configure AWS CLI

```bash
aws configure
# Enter your AWS Access Key ID
# Enter your AWS Secret Access Key
# Enter default region: us-east-1
# Enter default output format: json
```

### 3. Create Pulumi Account

1. Visit: https://app.pulumi.com/
2. Click "Sign Up"
3. Choose "Sign up with GitHub"
4. Authorize Pulumi
5. Create your organization name

### 4. Generate Pulumi Access Token

1. In Pulumi Cloud: Settings → Access Tokens
2. Click "Create Token"
3. Name: "GitHub Actions Token"
4. Copy and save the token securely

### 5. Initialize Pulumi Project

```bash
cd pulumi-demo

# Login to Pulumi
pulumi login

# Install Python dependencies
pip install -r requirements.txt

# Initialize stack
pulumi stack init dev

# Set AWS region
pulumi config set aws:region us-east-1

# Preview deployment
pulumi preview

# Deploy (when ready)
pulumi up
```

### 6. Setup AWS OIDC for GitHub Actions

#### Create OIDC Identity Provider in AWS

1. Go to AWS Console → IAM → Identity Providers
2. Click "Add Provider"
3. Select "OpenID Connect"
4. Provider URL: `https://token.actions.githubusercontent.com`
5. Audience: `sts.amazonaws.com`
6. Click "Add Provider"

#### Create IAM Role

1. Go to IAM → Roles → Create Role
2. Select "Web Identity"
3. Identity Provider: `token.actions.githubusercontent.com`
4. Audience: `sts.amazonaws.com`
5. Click "Next"

6. Add these policies:
   - `AmazonS3FullAccess`
   - `CloudFrontFullAccess`

7. Role name: `GitHubActionsRole`

8. Edit trust policy and replace with:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::YOUR_ACCOUNT_ID:oidc-provider/token.actions.githubusercontent.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "token.actions.githubusercontent.com:aud": "sts.amazonaws.com"
        },
        "StringLike": {
          "token.actions.githubusercontent.com:sub": "repo:YOUR_GITHUB_USERNAME/YOUR_REPO_NAME:*"
        }
      }
    }
  ]
}
```

Replace:
- `YOUR_ACCOUNT_ID` with your AWS account ID
- `YOUR_GITHUB_USERNAME` with your GitHub username
- `YOUR_REPO_NAME` with your repository name

9. Copy the Role ARN (you'll need this for GitHub)

### 7. Create GitHub Repository

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Pulumi static website"

# Create repository on GitHub (via web interface)
# Then add remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Push code
git push -u origin main
```

### 8. Configure GitHub Secrets

Go to your GitHub repository → Settings → Secrets and variables → Actions

**Secrets (click "New repository secret"):**
1. `PULUMI_ACCESS_TOKEN`
   - Value: Your Pulumi access token

2. `AWS_ACCESS_KEY_ID` (for non-OIDC workflows)
   - Value: Your AWS access key ID

3. `AWS_SECRET_ACCESS_KEY` (for non-OIDC workflows)
   - Value: Your AWS secret access key

**Variables (click "New repository variable"):**
1. `PULUMI_ORG`
   - Value: Your Pulumi organization name

2. `AWS_ROLE_ARN`
   - Value: ARN of the IAM role created above
   - Format: `arn:aws:iam::123456789012:role/GitHubActionsRole`

### 9. Create Pulumi ESC Environment

1. Go to Pulumi Cloud: https://app.pulumi.com/
2. Click on your organization
3. Go to Settings → Environments
4. Click "Create Environment"
5. Name: `aws-dev-oidc`
6. Copy content from `esc-environment.yaml`
7. Replace `YOUR_AWS_ACCOUNT_ID` with your actual AWS account ID
8. Save

### 10. Link ESC to Your Stack

```bash
pulumi config env add aws-dev-oidc
```

### 11. Test Deployment

**Option 1: Local Deployment**
```bash
pulumi up
```

**Option 2: GitHub Actions**
```bash
git push origin main
```

Watch the GitHub Actions workflow in your repository's Actions tab.

### 12. Verify Deployment

```bash
# Get outputs
pulumi stack output

# Get website URL
pulumi stack output website_url
```

Open the website URL in your browser to verify.

---

## Troubleshooting Commands

```bash
# Check Pulumi version
pulumi version

# Check AWS credentials
aws sts get-caller-identity

# Check Python version
python --version

# List Pulumi stacks
pulumi stack ls

# View stack details
pulumi stack

# View stack outputs
pulumi stack output --json

# Refresh stack state
pulumi refresh

# View recent updates
pulumi history
```

---

## Common Issues and Solutions

### Issue: "aws:index/s3Bucket:Bucket" resource already exists

**Solution:**
```bash
pulumi import aws:s3/bucket:Bucket website-bucket existing-bucket-name
```

### Issue: CloudFront distribution taking too long

**Solution:** CloudFront distributions typically take 15-20 minutes to fully deploy. This is normal.

### Issue: OIDC authentication failed

**Solution:**
1. Verify OIDC provider exists in AWS IAM
2. Check IAM role trust policy
3. Ensure repository name matches exactly in trust policy
4. Check GitHub Actions has `id-token: write` permission

### Issue: Pulumi state is locked

**Solution:**
```bash
pulumi cancel
```

### Issue: Python packages not found

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Testing Checklist

Before submitting your lab, test:

- [ ] `pulumi preview` works locally
- [ ] `pulumi up` deploys successfully locally
- [ ] Website accessible via CloudFront URL
- [ ] GitHub Actions deploy workflow succeeds
- [ ] GitHub Actions destroy workflow succeeds
- [ ] OIDC workflow authenticates successfully
- [ ] Pulumi dashboard shows stack details
- [ ] All screenshots captured

---

## Next Steps

1. Complete local deployment
2. Push to GitHub
3. Verify GitHub Actions workflows
4. Configure OIDC
5. Capture screenshots
6. Submit lab

---

**Need Help?**

- Pulumi Docs: https://www.pulumi.com/docs/
- AWS Docs: https://docs.aws.amazon.com/
- GitHub Actions Docs: https://docs.github.com/en/actions
