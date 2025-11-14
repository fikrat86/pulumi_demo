# 🚀 Quick Reference Guide - Pulumi Lab 7

## Essential Commands

### Pulumi Commands
```bash
# Login to Pulumi
pulumi login

# Initialize stack
pulumi stack init dev

# Set AWS region
pulumi config set aws:region us-east-1

# Preview changes
pulumi preview

# Deploy infrastructure
pulumi up

# Destroy infrastructure
pulumi destroy

# View stack outputs
pulumi stack output

# View outputs as JSON
pulumi stack output --json

# List stacks
pulumi stack ls

# Select stack
pulumi stack select dev

# Refresh state
pulumi refresh

# View history
pulumi history

# Export stack
pulumi stack export > stack.json

# Import stack
pulumi stack import < stack.json
```

### Git Commands
```bash
# Initialize repository
git init

# Add files
git add .

# Commit changes
git commit -m "Your message"

# Add remote
git remote add origin https://github.com/username/repo.git

# Push to GitHub
git push -u origin main

# Check status
git status

# View log
git log --oneline
```

### AWS CLI Commands
```bash
# Configure AWS
aws configure

# Get account ID
aws sts get-caller-identity

# List S3 buckets
aws s3 ls

# List CloudFront distributions
aws cloudfront list-distributions

# Verify OIDC provider
aws iam list-open-id-connect-providers

# Get role details
aws iam get-role --role-name GitHubActionsRole
```

---

## Required Information Checklist

Before starting, gather:

- [ ] AWS Account ID
- [ ] AWS Access Key ID
- [ ] AWS Secret Access Key
- [ ] Pulumi Access Token
- [ ] GitHub Username
- [ ] GitHub Repository Name
- [ ] Pulumi Organization Name

---

## GitHub Secrets Setup

| Secret/Variable Name | Type | Value |
|---------------------|------|-------|
| `PULUMI_ACCESS_TOKEN` | Secret | Your Pulumi token |
| `AWS_ACCESS_KEY_ID` | Secret | AWS access key |
| `AWS_SECRET_ACCESS_KEY` | Secret | AWS secret key |
| `PULUMI_ORG` | Variable | Your Pulumi org |
| `AWS_ROLE_ARN` | Variable | IAM role ARN |

---

## URLs to Bookmark

| Service | URL |
|---------|-----|
| Pulumi Cloud | https://app.pulumi.com/ |
| AWS Console | https://console.aws.amazon.com/ |
| Your GitHub Repo | https://github.com/USERNAME/REPO |
| Pulumi Docs | https://www.pulumi.com/docs/ |
| AWS OIDC Guide | https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services |

---

## Stack Outputs Reference

After deployment, these outputs are available:

| Output | Description |
|--------|-------------|
| `bucket_name` | S3 bucket name |
| `bucket_website_url` | S3 website endpoint |
| `cloudfront_url` | CloudFront domain |
| `cloudfront_distribution_id` | Distribution ID |
| `website_url` | Full HTTPS URL |

Access with:
```bash
pulumi stack output website_url
```

---

## File Structure

```
pulumi-demo/
├── .github/workflows/
│   ├── deploy.yml          # Standard deployment
│   ├── deploy-oidc.yml     # OIDC deployment  
│   └── destroy.yml         # Destroy resources
├── website/
│   ├── index.html
│   ├── error.html
│   ├── styles.css
│   └── script.js
├── __main__.py             # Main Pulumi code
├── Pulumi.yaml             # Project config
├── requirements.txt        # Python deps
├── esc-environment.yaml    # ESC config
├── README.md              # Main docs
├── SETUP.md               # Setup guide
└── AWS-OIDC-SETUP.md      # OIDC guide
```

---

## Deployment Workflow

1. **Local Setup**
   ```bash
   pip install -r requirements.txt
   pulumi login
   pulumi stack init dev
   pulumi config set aws:region us-east-1
   ```

2. **Deploy Locally**
   ```bash
   pulumi preview
   pulumi up
   ```

3. **Setup GitHub**
   - Create repository
   - Add secrets and variables
   - Push code
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

4. **Verify Deployment**
   - Check GitHub Actions
   - Check Pulumi Dashboard
   - Visit website URL

5. **Configure OIDC**
   - Create OIDC provider in AWS
   - Create IAM role
   - Create Pulumi ESC environment
   - Run OIDC workflow

6. **Capture Screenshots**
   - Pulumi dashboard
   - GitHub Actions deploy
   - GitHub Actions destroy
   - OIDC evidence

---

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| `pulumi login` fails | Run: `pulumi login` and paste token |
| AWS credentials error | Run: `aws configure` |
| Python packages missing | Run: `pip install -r requirements.txt` |
| Stack already exists | Run: `pulumi stack select dev` |
| CloudFront slow | Wait 15-20 minutes (normal) |
| OIDC fails | Check trust policy repository name |
| Deployment fails | Check AWS permissions |
| State locked | Run: `pulumi cancel` |

---

## Common Error Messages

### "aws:s3/bucket:Bucket already exists"
```bash
# Import existing bucket
pulumi import aws:s3/bucket:Bucket website-bucket bucket-name

# Or use different name
pulumi config set bucketName my-unique-bucket-name
```

### "Access Denied" errors
```bash
# Check AWS credentials
aws sts get-caller-identity

# Reconfigure if needed
aws configure
```

### "No valid credential sources found"
```bash
# Set environment variables
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
export AWS_REGION=us-east-1
```

---

## Testing Commands

```bash
# Test AWS connection
aws s3 ls

# Test Pulumi connection
pulumi whoami

# Preview without deploying
pulumi preview

# Dry run destroy
pulumi destroy --preview-only

# Get website URL
pulumi stack output website_url

# Open website
start $(pulumi stack output website_url)  # Windows
open $(pulumi stack output website_url)   # macOS
```

---

## Screenshot Checklist

### a. Pulumi Dashboard (5 marks)
- [ ] Stack name visible
- [ ] Resources list visible
- [ ] Outputs visible
- [ ] Update history visible

### b. Deploy Workflow (5 marks)
- [ ] Workflow name visible
- [ ] All steps successful (✓)
- [ ] Resources created shown
- [ ] Outputs displayed

### c. Destroy Workflow (10 marks)
- [ ] Workflow name visible
- [ ] Confirmation step shown
- [ ] Destroy successful
- [ ] Resources removed confirmed

### d. OIDC Evidence (20 marks)
- [ ] ESC environment config
- [ ] AWS IAM role trust policy
- [ ] OIDC workflow success
- [ ] AWS identity verification
- [ ] No long-lived credentials used

---

## Time Estimates

| Task | Estimated Time |
|------|---------------|
| Setup accounts | 15 minutes |
| Install software | 10 minutes |
| Local deployment | 30 minutes |
| GitHub setup | 15 minutes |
| OIDC configuration | 30 minutes |
| Testing | 15 minutes |
| Screenshots | 10 minutes |
| **Total** | **~2 hours** |

Note: CloudFront deployment adds 15-20 minutes

---

## Submission Checklist

Before submitting:

- [ ] All code pushed to GitHub
- [ ] README.md completed
- [ ] Local deployment tested
- [ ] GitHub Actions deploy tested
- [ ] GitHub Actions destroy tested
- [ ] OIDC configured and tested
- [ ] 4 screenshots captured
- [ ] Screenshots labeled clearly
- [ ] Resources destroyed (to save costs)

---

## Cost Optimization

To minimize AWS costs:

1. **Destroy resources after screenshots**
   ```bash
   pulumi destroy
   ```

2. **Use minimal CloudFront settings**
   - Price Class 100 (already configured)
   
3. **Delete S3 bucket contents before destroy**
   ```bash
   aws s3 rm s3://bucket-name --recursive
   ```

4. **Monitor billing**
   - Check AWS Billing Dashboard
   - Set up billing alerts

---

## Support Resources

- **Pulumi Community**: https://pulumi.com/community
- **Pulumi Slack**: https://slack.pulumi.com
- **GitHub Actions Docs**: https://docs.github.com/actions
- **AWS Documentation**: https://docs.aws.amazon.com

---

## Quick Tips

💡 **Tip 1**: Always run `pulumi preview` before `pulumi up`

💡 **Tip 2**: CloudFront takes 15-20 minutes to deploy - be patient

💡 **Tip 3**: Save your Pulumi token securely - you'll need it

💡 **Tip 4**: Test OIDC locally first using AWS CLI

💡 **Tip 5**: Destroy resources after lab to avoid charges

💡 **Tip 6**: Keep screenshots organized by requirement

💡 **Tip 7**: Document your AWS account ID - you'll need it multiple times

💡 **Tip 8**: Use meaningful commit messages

---

**Good luck! 🎓**
