# ✓ Lab 7 Completion Checklist

Use this checklist to track your progress through the lab.

---

## Phase 1: Account Setup ⏱️ 15 minutes

### Pulumi Cloud Account
- [ ] Go to https://app.pulumi.com/
- [ ] Sign up with GitHub account
- [ ] Verify email if required
- [ ] Note your organization name: ________________
- [ ] Create access token (Settings → Access Tokens)
- [ ] Save token securely: ________________

### AWS Account
- [ ] Login to AWS Console
- [ ] Note your AWS Account ID: ________________
- [ ] Verify you have admin or sufficient permissions
- [ ] Note AWS region to use: ________________ (suggest: us-east-1)

### GitHub Account
- [ ] Login to GitHub
- [ ] Note your GitHub username: ________________
- [ ] Ready to create new repository

---

## Phase 2: Local Environment Setup ⏱️ 20 minutes

### Install Software
- [ ] Python 3.11+ installed
  ```bash
  python --version
  ```
- [ ] Pulumi CLI installed
  ```bash
  pulumi version
  ```
- [ ] AWS CLI installed
  ```bash
  aws --version
  ```
- [ ] Git installed
  ```bash
  git --version
  ```

### Configure AWS CLI
- [ ] Run `aws configure`
- [ ] Enter AWS Access Key ID
- [ ] Enter AWS Secret Access Key
- [ ] Set default region (us-east-1)
- [ ] Set output format (json)
- [ ] Test: `aws sts get-caller-identity`

### Install Python Dependencies
- [ ] Navigate to pulumi-demo directory
- [ ] Run: `pip install -r requirements.txt`
- [ ] Verify installation successful

---

## Phase 3: Local Deployment Testing ⏱️ 30 minutes

### Initialize Pulumi
- [ ] Run: `pulumi login`
- [ ] Enter Pulumi access token when prompted
- [ ] Verify login: `pulumi whoami`
- [ ] Organization shown: ________________

### Create Stack
- [ ] Run: `pulumi stack init dev`
- [ ] Stack created successfully
- [ ] Run: `pulumi stack ls` to verify

### Configure Stack
- [ ] Run: `pulumi config set aws:region us-east-1`
- [ ] Verify: `pulumi config`

### Preview Deployment
- [ ] Run: `pulumi preview`
- [ ] Review resources to be created:
  - [ ] S3 Bucket
  - [ ] S3 Bucket Policy
  - [ ] S3 Bucket Objects (website files)
  - [ ] CloudFront Origin Access Identity
  - [ ] CloudFront Distribution
  - [ ] S3 Ownership Controls
  - [ ] S3 Public Access Block
- [ ] Total resources: ~10-15

### Deploy Infrastructure
- [ ] Run: `pulumi up`
- [ ] Confirm: `yes`
- [ ] Wait for deployment (15-20 minutes for CloudFront)
- [ ] Deployment successful

### Verify Deployment
- [ ] Run: `pulumi stack output`
- [ ] Note outputs:
  - bucket_name: ________________
  - cloudfront_url: ________________
  - website_url: ________________
- [ ] Open website URL in browser
- [ ] Website loads correctly
- [ ] Test 404 page: add `/nonexistent` to URL
- [ ] Error page displays

---

## Phase 4: GitHub Repository Setup ⏱️ 20 minutes

### Create Repository
- [ ] Go to GitHub → New Repository
- [ ] Repository name: ________________ (e.g., pulumi-static-website)
- [ ] Set to Public or Private
- [ ] Do NOT initialize with README
- [ ] Create repository
- [ ] Note repo URL: ________________

### Push Code to GitHub
- [ ] In pulumi-demo directory, run:
  ```bash
  git init
  git add .
  git commit -m "Initial commit: Pulumi static website"
  git branch -M main
  git remote add origin YOUR_REPO_URL
  git push -u origin main
  ```
- [ ] Verify code pushed successfully
- [ ] Check GitHub repository shows all files

### Configure GitHub Secrets
Go to: Repository → Settings → Secrets and variables → Actions

#### Add Secrets:
- [ ] Click "New repository secret"
- [ ] Name: `PULUMI_ACCESS_TOKEN`
- [ ] Value: Your Pulumi token
- [ ] Add secret

- [ ] Click "New repository secret"
- [ ] Name: `AWS_ACCESS_KEY_ID`
- [ ] Value: Your AWS access key
- [ ] Add secret

- [ ] Click "New repository secret"
- [ ] Name: `AWS_SECRET_ACCESS_KEY`
- [ ] Value: Your AWS secret key
- [ ] Add secret

#### Add Variables:
- [ ] Click "Variables" tab
- [ ] Click "New repository variable"
- [ ] Name: `PULUMI_ORG`
- [ ] Value: Your Pulumi organization name
- [ ] Add variable

- [ ] Click "New repository variable"
- [ ] Name: `AWS_ROLE_ARN`
- [ ] Value: (Will fill after OIDC setup)
- [ ] Add variable

---

## Phase 5: Test GitHub Actions Deployment ⏱️ 15 minutes

### First Deployment
- [ ] Destroy local resources first: `pulumi destroy`
- [ ] Confirm: `yes`
- [ ] Wait for destruction to complete

### Trigger GitHub Actions
- [ ] Make a small change (e.g., edit README.md)
- [ ] Commit and push:
  ```bash
  git add .
  git commit -m "Test GitHub Actions deployment"
  git push origin main
  ```

### Monitor Workflow
- [ ] Go to GitHub → Actions tab
- [ ] See "Deploy to AWS with Pulumi" workflow running
- [ ] Click on the workflow run
- [ ] Watch each step execute
- [ ] All steps complete successfully ✓
- [ ] Review outputs shown

### Verify Deployment
- [ ] Check Pulumi Cloud dashboard
- [ ] Stack updated via GitHub Actions
- [ ] Get website URL from workflow output
- [ ] Visit website - it should be live

### 📸 SCREENSHOT a: Pulumi Dashboard (5 marks)
- [ ] Go to https://app.pulumi.com/
- [ ] Navigate to your stack
- [ ] Capture screenshot showing:
  - [ ] Stack name and status
  - [ ] List of resources
  - [ ] Stack outputs
  - [ ] Recent update from GitHub Actions
- [ ] Save as: `screenshot-a-pulumi-dashboard.png`

### 📸 SCREENSHOT b: GitHub Actions Deploy (5 marks)
- [ ] Go to GitHub → Actions
- [ ] Click on successful deployment workflow
- [ ] Capture screenshot showing:
  - [ ] Workflow name and status (✓)
  - [ ] All steps completed
  - [ ] "Deploy with Pulumi" step expanded
  - [ ] Stack outputs visible
- [ ] Save as: `screenshot-b-github-deploy.png`

---

## Phase 6: Test Destruction Pipeline ⏱️ 10 minutes

### Trigger Destroy Workflow
- [ ] Go to GitHub → Actions
- [ ] Select "Destroy AWS Infrastructure" workflow
- [ ] Click "Run workflow"
- [ ] Type "destroy" in confirmation field
- [ ] Click "Run workflow" button

### Monitor Destruction
- [ ] Click on the running workflow
- [ ] Watch validation step
- [ ] Watch destruction steps
- [ ] All steps complete successfully ✓
- [ ] Resources destroyed confirmed

### 📸 SCREENSHOT c: GitHub Actions Destroy (10 marks)
- [ ] Capture screenshot showing:
  - [ ] Workflow name: "Destroy AWS Infrastructure"
  - [ ] Status: Success (✓)
  - [ ] Validation step passed
  - [ ] Destroy step completed
  - [ ] Confirmation message visible
- [ ] Save as: `screenshot-c-github-destroy.png`

### Verify Destruction
- [ ] Check Pulumi dashboard - resources removed
- [ ] Check AWS Console - S3 bucket gone
- [ ] Check AWS Console - CloudFront distribution deleted

---

## Phase 7: OIDC Configuration ⏱️ 45 minutes

### Create AWS OIDC Identity Provider
- [ ] Go to AWS Console → IAM → Identity Providers
- [ ] Click "Add provider"
- [ ] Provider type: OpenID Connect
- [ ] Provider URL: `https://token.actions.githubusercontent.com`
- [ ] Click "Get thumbprint"
- [ ] Audience: `sts.amazonaws.com`
- [ ] Add provider
- [ ] Provider ARN: ________________

### Create IAM Role
- [ ] Go to IAM → Roles → Create role
- [ ] Trusted entity: Web identity
- [ ] Identity provider: token.actions.githubusercontent.com
- [ ] Audience: sts.amazonaws.com
- [ ] Click Next

#### Attach Permissions
- [ ] Search and select: `AmazonS3FullAccess`
- [ ] Search and select: `CloudFrontFullAccess`
- [ ] Click Next

#### Name Role
- [ ] Role name: `GitHubActionsRole`
- [ ] Description: "Role for GitHub Actions OIDC"
- [ ] Create role

#### Edit Trust Policy
- [ ] Go to role → Trust relationships → Edit
- [ ] Replace with trust policy from AWS-OIDC-SETUP.md
- [ ] Update placeholders:
  - YOUR_AWS_ACCOUNT_ID → ________________
  - YOUR_GITHUB_USERNAME → ________________
  - YOUR_REPO_NAME → ________________
- [ ] Save changes
- [ ] Copy Role ARN: ________________

### Update GitHub Variable
- [ ] Go to GitHub → Settings → Secrets and variables → Actions
- [ ] Click Variables tab
- [ ] Edit `AWS_ROLE_ARN` variable
- [ ] Paste the Role ARN
- [ ] Save

### Create Pulumi ESC Environment
- [ ] Go to Pulumi Cloud: https://app.pulumi.com/
- [ ] Click organization → Settings → Environments
- [ ] Click "Create environment"
- [ ] Environment name: `aws-dev-oidc`
- [ ] Copy content from `esc-environment.yaml`
- [ ] Replace `YOUR_AWS_ACCOUNT_ID` with your account ID
- [ ] Save environment

### Link ESC to Stack (Local)
- [ ] Run: `pulumi config env add aws-dev-oidc`
- [ ] Verify: `pulumi config env`

### Test OIDC Deployment
- [ ] Make a change to trigger workflow
- [ ] Edit website/index.html (add a comment)
- [ ] Commit and push:
  ```bash
  git add .
  git commit -m "Test OIDC deployment"
  git push origin main
  ```

### Monitor OIDC Workflow
- [ ] Go to GitHub → Actions
- [ ] See "Deploy with OIDC (ESC)" workflow running
- [ ] Click on workflow run
- [ ] Watch "Configure AWS Credentials with OIDC" step
- [ ] Watch "Verify AWS Identity" step
- [ ] All steps succeed ✓

### 📸 SCREENSHOT d: OIDC Evidence (20 marks)

#### Screenshot d1: Pulumi ESC Environment
- [ ] Go to Pulumi Cloud → Environments
- [ ] Open `aws-dev-oidc` environment
- [ ] Capture screenshot showing:
  - [ ] Environment name
  - [ ] YAML configuration with OIDC settings
  - [ ] AWS role ARN visible
- [ ] Save as: `screenshot-d1-esc-environment.png`

#### Screenshot d2: AWS IAM Role
- [ ] Go to AWS Console → IAM → Roles
- [ ] Open `GitHubActionsRole`
- [ ] Click "Trust relationships" tab
- [ ] Capture screenshot showing:
  - [ ] Role name
  - [ ] Trust policy with OIDC provider
  - [ ] GitHub repository in condition
- [ ] Save as: `screenshot-d2-iam-role.png`

#### Screenshot d3: OIDC Workflow Success
- [ ] Go to GitHub → Actions
- [ ] Open successful OIDC deployment run
- [ ] Expand "Verify AWS Identity" step
- [ ] Capture screenshot showing:
  - [ ] Workflow name: "Deploy with OIDC"
  - [ ] All steps successful
  - [ ] AWS identity output
  - [ ] Role ARN in output
- [ ] Save as: `screenshot-d3-oidc-workflow.png`

#### Screenshot d4: Deployed Resources
- [ ] Go to Pulumi Cloud dashboard
- [ ] View stack after OIDC deployment
- [ ] Capture screenshot showing:
  - [ ] Resources deployed
  - [ ] Update source: GitHub Actions
  - [ ] OIDC authentication used
- [ ] Save as: `screenshot-d4-oidc-resources.png`

---

## Phase 8: Final Verification ⏱️ 10 minutes

### Check All Screenshots
- [ ] `screenshot-a-pulumi-dashboard.png` - Clear and readable
- [ ] `screenshot-b-github-deploy.png` - Shows successful deployment
- [ ] `screenshot-c-github-destroy.png` - Shows successful destruction
- [ ] `screenshot-d1-esc-environment.png` - ESC configuration visible
- [ ] `screenshot-d2-iam-role.png` - IAM role trust policy visible
- [ ] `screenshot-d3-oidc-workflow.png` - OIDC workflow success
- [ ] `screenshot-d4-oidc-resources.png` - Resources deployed via OIDC

### Verify All Requirements Met
- [ ] Pulumi Cloud account created ✓
- [ ] GitHub repository set up ✓
- [ ] Static website built and deployed ✓
- [ ] S3 bucket created ✓
- [ ] CloudFront distribution created ✓
- [ ] GitHub Actions deploy pipeline working ✓
- [ ] GitHub Actions destroy pipeline working ✓
- [ ] Pulumi ESC configured ✓
- [ ] OIDC authentication working ✓

### Test Website One Last Time
- [ ] Deploy using OIDC workflow
- [ ] Get website URL from outputs
- [ ] Visit website - loads correctly
- [ ] Test error page - displays correctly
- [ ] Website served over HTTPS
- [ ] CloudFront headers present

---

## Phase 9: Cleanup ⏱️ 5 minutes

### Destroy Resources (Save Costs!)
- [ ] Run destroy workflow via GitHub Actions, OR
- [ ] Run locally: `pulumi destroy`
- [ ] Confirm destruction: `yes`
- [ ] Wait for completion
- [ ] All resources removed ✓

### Verify Cleanup
- [ ] Check AWS S3 - bucket deleted
- [ ] Check AWS CloudFront - distribution deleted
- [ ] Check Pulumi dashboard - stack empty or removed

---

## Phase 10: Submission Preparation ⏱️ 5 minutes

### Organize Screenshots
- [ ] Create folder: `lab7-screenshots`
- [ ] Move all screenshots to folder
- [ ] Rename if needed for clarity
- [ ] Verify all are included

### Prepare Submission Document
Create a document with:
- [ ] Your name and student ID
- [ ] Lab title: "Lab 7: Pulumi Static Website"
- [ ] GitHub repository URL
- [ ] Brief description of what you built
- [ ] All screenshots with labels:
  - [ ] Screenshot a: Pulumi Dashboard (5 marks)
  - [ ] Screenshot b: GitHub Deploy (5 marks)
  - [ ] Screenshot c: GitHub Destroy (10 marks)
  - [ ] Screenshots d1-d4: OIDC Evidence (20 marks)

### Final Checks
- [ ] All screenshots are clear and readable
- [ ] GitHub repository is accessible
- [ ] Code is properly documented
- [ ] README.md is complete
- [ ] All requirements met

---

## 🎉 Completion!

### You've Successfully:
✅ Created Pulumi Cloud account  
✅ Set up GitHub repository  
✅ Built static website with S3 and CloudFront  
✅ Implemented CI/CD deployment pipeline  
✅ Implemented CI/CD destruction pipeline  
✅ Configured Pulumi ESC with OIDC  
✅ Captured all required screenshots  
✅ Cleaned up AWS resources  

### Total Time: ~2-3 hours

---

## 📤 Ready to Submit!

Submission includes:
1. ✓ GitHub repository URL
2. ✓ Screenshot a: Pulumi dashboard (5 marks)
3. ✓ Screenshot b: GitHub deployment (5 marks)
4. ✓ Screenshot c: GitHub destruction (10 marks)
5. ✓ Screenshots d1-d4: OIDC evidence (20 marks)

**Total: 40 marks**

---

## 🎓 Learning Achieved:

- ✓ Infrastructure as Code with Pulumi
- ✓ AWS S3 static hosting
- ✓ CloudFront CDN configuration
- ✓ GitHub Actions CI/CD
- ✓ OIDC authentication
- ✓ Pulumi ESC secrets management
- ✓ DevOps best practices

---

**Congratulations! You've completed Lab 7! 🎉🚀**

---

*Date Completed: ________________*  
*Time Taken: ________________*  
*Notes: ________________________________*
