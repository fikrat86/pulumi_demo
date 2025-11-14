# Lab 7: Pulumi Static Website with CI/CD

This project demonstrates deploying a static website to AWS S3 with CloudFront CDN using Pulumi Infrastructure as Code and GitHub Actions CI/CD pipelines.

## 🎯 Lab Objectives

1. ✅ Create Pulumi Cloud Account
2. ✅ Setup GitHub repository for Pulumi code
3. ✅ Build a static website using S3 and CloudFront
4. ✅ Implement CI/CD pipeline for deployment
5. ✅ Implement CI/CD pipeline for destruction
6. ✅ Configure Pulumi ESC with OIDC authentication

---

## 📋 Prerequisites

- AWS Account with appropriate permissions
- Pulumi Cloud Account (https://app.pulumi.com/)
- GitHub Account
- Python 3.11 or higher
- AWS CLI configured locally (for initial setup)

---

## 🚀 Quick Start

### Step 1: Create Pulumi Cloud Account

1. Go to https://app.pulumi.com/
2. Sign up using your GitHub account
3. Create a new organization (or use your default org)
4. Generate a Pulumi Access Token:
   - Go to Settings → Access Tokens
   - Click "Create Token"
   - Save the token securely

### Step 2: Setup GitHub Repository

1. Create a new repository on GitHub
2. Clone this code to your repository:
   ```bash
   git init
   git add .
   git commit -m "Initial Pulumi static website setup"
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

### Step 3: Configure GitHub Secrets

Add the following secrets to your GitHub repository (Settings → Secrets and variables → Actions):

**Required Secrets:**
- `PULUMI_ACCESS_TOKEN`: Your Pulumi access token
- `AWS_ACCESS_KEY_ID`: AWS access key (for non-OIDC workflow)
- `AWS_SECRET_ACCESS_KEY`: AWS secret key (for non-OIDC workflow)

**Required Variables:**
- `PULUMI_ORG`: Your Pulumi organization name
- `AWS_ROLE_ARN`: ARN of the AWS IAM role for OIDC (format: `arn:aws:iam::ACCOUNT_ID:role/ROLE_NAME`)

### Step 4: Local Development Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Login to Pulumi:
   ```bash
   pulumi login
   ```

3. Initialize a new stack:
   ```bash
   pulumi stack init dev
   ```

4. Configure AWS region:
   ```bash
   pulumi config set aws:region us-east-1
   ```

5. Preview the deployment:
   ```bash
   pulumi preview
   ```

6. Deploy the infrastructure:
   ```bash
   pulumi up
   ```

---

## 🏗️ Infrastructure Components

### AWS Resources Created:

1. **S3 Bucket**
   - Configured for static website hosting
   - Contains index.html and error.html
   - Bucket policy allows CloudFront access

2. **CloudFront Distribution**
   - Global CDN for content delivery
   - HTTPS redirect enabled
   - Custom error pages configured
   - Origin Access Identity for secure S3 access

3. **Additional Resources**
   - S3 Bucket Ownership Controls
   - S3 Public Access Block settings
   - CloudFront Origin Access Identity

---

## 🔄 CI/CD Pipelines

### Pipeline 1: Deploy Infrastructure (`deploy.yml`)

**Trigger:** Push to main branch or manual dispatch

**Steps:**
1. Checkout code
2. Setup Python environment
3. Install dependencies
4. Configure AWS credentials
5. Run `pulumi up` to deploy resources
6. Display stack outputs

**Usage:**
```bash
# Push to main branch
git push origin main

# Or trigger manually from GitHub Actions UI
```

### Pipeline 2: Destroy Infrastructure (`destroy.yml`)

**Trigger:** Manual dispatch only (with confirmation)

**Steps:**
1. Validate destruction confirmation
2. Checkout code
3. Setup Python environment
4. Install dependencies
5. Configure AWS credentials
6. Run `pulumi destroy` to remove all resources

**Usage:**
1. Go to Actions tab in GitHub
2. Select "Destroy AWS Infrastructure"
3. Click "Run workflow"
4. Type "destroy" to confirm
5. Click "Run workflow"

### Pipeline 3: Deploy with OIDC (`deploy-oidc.yml`)

**Trigger:** Push to main branch or manual dispatch

**Steps:**
1. Checkout code
2. Setup Python environment
3. Configure AWS credentials via OIDC (no long-lived credentials)
4. Verify AWS identity
5. Deploy with Pulumi using ESC
6. Display deployment information

**Features:**
- ✅ No long-lived AWS credentials
- ✅ Enhanced security with temporary credentials
- ✅ OIDC-based authentication
- ✅ Automatic credential rotation

---

## 🔐 Pulumi ESC Configuration with OIDC

### What is Pulumi ESC?

Pulumi Environments, Secrets, and Configuration (ESC) is a centralized service for managing:
- Environment configurations
- Secrets
- Cloud provider credentials
- OIDC authentication

### Setting up AWS OIDC with Pulumi ESC

#### Step 1: Create AWS IAM Role for OIDC

1. Create an IAM OIDC Identity Provider in AWS:
   - Provider URL: `https://token.actions.githubusercontent.com`
   - Audience: `sts.amazonaws.com`

2. Create an IAM Role with the following trust policy:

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
          "token.actions.githubusercontent.com:sub": "repo:YOUR_GITHUB_USERNAME/YOUR_REPO:*"
        }
      }
    }
  ]
}
```

3. Attach the following AWS managed policies to the role:
   - `AmazonS3FullAccess`
   - `CloudFrontFullAccess`

#### Step 2: Create Pulumi ESC Environment

1. Go to Pulumi Cloud Console: https://app.pulumi.com/
2. Navigate to Settings → Environments
3. Click "Create Environment"
4. Name it: `aws-dev-oidc`
5. Add the configuration from `esc-environment.yaml`
6. Replace `YOUR_AWS_ACCOUNT_ID` with your actual AWS account ID
7. Save the environment

#### Step 3: Link ESC to Your Stack

```bash
pulumi config env add aws-dev-oidc
```

#### Step 4: Test OIDC Deployment

Push code to GitHub and the `deploy-oidc.yml` workflow will:
1. Authenticate to AWS using OIDC (no static credentials)
2. Deploy infrastructure with temporary credentials
3. Display proof of OIDC authentication

---

## 📸 Screenshots Required for Lab Submission

### a. Pulumi Dashboard Stack Details (5 Marks)

**What to capture:**
1. Go to https://app.pulumi.com/
2. Navigate to your stack (`static-website-s3-cloudfront/dev`)
3. Take a screenshot showing:
   - Stack name and status
   - Resources deployed (S3 bucket, CloudFront distribution, etc.)
   - Stack outputs (bucket name, CloudFront URL, website URL)
   - Recent update history

### b. GitHub Actions - Resources Deployed (5 Marks)

**What to capture:**
1. Go to your GitHub repository
2. Click on "Actions" tab
3. Select a successful deployment workflow run
4. Take a screenshot showing:
   - Workflow name and status (✓ Success)
   - All steps completed successfully
   - "Deploy with Pulumi" step showing resources created
   - Stack outputs displayed

### c. GitHub Actions - Resources Destroyed (10 Marks)

**What to capture:**
1. Trigger the "Destroy AWS Infrastructure" workflow
2. Type "destroy" to confirm
3. Wait for workflow to complete
4. Take a screenshot showing:
   - Workflow name: "Destroy AWS Infrastructure"
   - Status: Success
   - All steps completed
   - "Destroy with Pulumi" step showing resources removed
   - Confirmation message

### d. Pulumi ESC with OIDC Authentication (20 Marks)

**What to capture (multiple screenshots):**

1. **Pulumi ESC Environment Configuration:**
   - Settings → Environments → aws-dev-oidc
   - Show the YAML configuration with AWS OIDC settings

2. **AWS IAM Role for OIDC:**
   - IAM Console → Roles → GitHubActionsRole
   - Show trust policy with GitHub OIDC provider
   - Show attached policies

3. **GitHub Actions OIDC Workflow:**
   - Actions → Deploy with OIDC (ESC)
   - Show successful run with OIDC authentication
   - Show "Verify AWS Identity" step output
   - Show "Display OIDC Information" step

4. **Deployed Resources with OIDC:**
   - Show CloudFormation/Pulumi dashboard with resources deployed via OIDC
   - Show stack outputs
   - Highlight that no long-lived credentials were used

---

## 🧪 Testing Your Deployment

After deployment, you can test your website:

1. Get the CloudFront URL:
   ```bash
   pulumi stack output website_url
   ```

2. Open the URL in your browser

3. Verify:
   - ✅ Website loads with custom styling
   - ✅ Navigation works
   - ✅ 404 error page displays correctly
   - ✅ HTTPS is enabled
   - ✅ Content is served from CloudFront

---

## 📊 Stack Outputs

After deployment, the following outputs are available:

- `bucket_name`: S3 bucket name
- `bucket_website_url`: S3 website endpoint
- `cloudfront_url`: CloudFront distribution domain
- `cloudfront_distribution_id`: CloudFront distribution ID
- `website_url`: Full HTTPS URL to access your website

View outputs:
```bash
pulumi stack output
pulumi stack output --json
```

---

## 🧹 Cleanup

To destroy all resources:

**Option 1: GitHub Actions**
1. Go to Actions → Destroy AWS Infrastructure
2. Run workflow with "destroy" confirmation

**Option 2: Local Command**
```bash
pulumi destroy
```

**Option 3: Remove Stack**
```bash
pulumi stack rm dev
```

---

## 🔍 Troubleshooting

### Common Issues:

1. **Pulumi Login Failed**
   ```bash
   pulumi login
   # Enter your access token when prompted
   ```

2. **AWS Credentials Not Found**
   ```bash
   aws configure
   # Or set environment variables
   export AWS_ACCESS_KEY_ID=your_key
   export AWS_SECRET_ACCESS_KEY=your_secret
   ```

3. **Python Dependencies Missing**
   ```bash
   pip install -r requirements.txt
   ```

4. **CloudFront Distribution Takes Long**
   - CloudFront distributions can take 15-20 minutes to deploy
   - This is normal AWS behavior

5. **OIDC Authentication Failed**
   - Verify AWS OIDC provider is configured
   - Check IAM role trust policy
   - Ensure GitHub repository matches the condition

---

## 📚 Resources

- [Pulumi Documentation](https://www.pulumi.com/docs/)
- [Pulumi AWS Provider](https://www.pulumi.com/registry/packages/aws/)
- [Pulumi ESC Documentation](https://www.pulumi.com/docs/pulumi-cloud/esc/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [AWS OIDC with GitHub Actions](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services)

---

## 📝 Project Structure

```
pulumi-demo/
├── .github/
│   └── workflows/
│       ├── deploy.yml           # Main deployment pipeline
│       ├── deploy-oidc.yml      # OIDC-based deployment
│       └── destroy.yml          # Destruction pipeline
├── website/
│   ├── index.html              # Main website page
│   ├── error.html              # 404 error page
│   ├── styles.css              # Website styling
│   └── script.js               # Website JavaScript
├── __main__.py                 # Pulumi infrastructure code
├── Pulumi.yaml                 # Pulumi project configuration
├── requirements.txt            # Python dependencies
├── esc-environment.yaml        # Pulumi ESC configuration
└── README.md                   # This file
```

---

## ✅ Verification Checklist

Before submitting your lab, ensure:

- [ ] Pulumi Cloud account created
- [ ] GitHub repository set up with code
- [ ] GitHub secrets and variables configured
- [ ] Deployment workflow runs successfully
- [ ] Website is accessible via CloudFront URL
- [ ] Destruction workflow runs successfully
- [ ] Pulumi ESC environment configured
- [ ] OIDC authentication working
- [ ] All 4 screenshots captured:
  - [ ] Pulumi dashboard stack details
  - [ ] GitHub Actions deployment success
  - [ ] GitHub Actions destruction success
  - [ ] OIDC authentication evidence

---

## 🎓 Learning Outcomes

By completing this lab, you will:

1. Understand Infrastructure as Code with Pulumi
2. Deploy cloud resources to AWS programmatically
3. Configure CI/CD pipelines with GitHub Actions
4. Implement secure OIDC authentication
5. Manage secrets and configuration with Pulumi ESC
6. Deploy and manage a production-grade static website
7. Understand CloudFront CDN concepts
8. Practice DevOps best practices

---

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section
2. Review Pulumi documentation
3. Check GitHub Actions logs
4. Verify AWS permissions
5. Consult with your instructor

---

**Good luck with your lab! 🚀**
