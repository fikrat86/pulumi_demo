# AWS IAM Trust Policy for GitHub OIDC

## Step-by-Step: Creating AWS OIDC Provider and Role

### Part 1: Create OIDC Identity Provider

1. **Login to AWS Console**
   - Navigate to IAM service

2. **Create Identity Provider**
   - Go to: IAM → Identity Providers → Add Provider
   - Provider Type: OpenID Connect
   - Provider URL: `https://token.actions.githubusercontent.com`
   - Audience: `sts.amazonaws.com`
   - Click "Get Thumbprint" (AWS will auto-populate)
   - Click "Add Provider"

### Part 2: Create IAM Role

1. **Start Role Creation**
   - Go to: IAM → Roles → Create Role
   - Trusted Entity Type: Web Identity
   - Identity Provider: token.actions.githubusercontent.com
   - Audience: sts.amazonaws.com

2. **Attach Permissions**
   
   Click "Next: Permissions" and attach these policies:
   - `AmazonS3FullAccess`
   - `CloudFrontFullAccess`
   
   Or create a custom policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:*",
        "cloudfront:*",
        "iam:GetRole",
        "iam:PassRole"
      ],
      "Resource": "*"
    }
  ]
}
```

3. **Name the Role**
   - Role name: `GitHubActionsRole`
   - Description: `Role for GitHub Actions to deploy Pulumi infrastructure`

4. **Edit Trust Policy**
   
   After creating the role, go to the role and edit the trust relationship:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::YOUR_AWS_ACCOUNT_ID:oidc-provider/token.actions.githubusercontent.com"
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

**Replace the following:**
- `YOUR_AWS_ACCOUNT_ID`: Your 12-digit AWS account ID (e.g., 123456789012)
- `YOUR_GITHUB_USERNAME`: Your GitHub username
- `YOUR_REPO_NAME`: Your repository name

**Example:**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::123456789012:oidc-provider/token.actions.githubusercontent.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "token.actions.githubusercontent.com:aud": "sts.amazonaws.com"
        },
        "StringLike": {
          "token.actions.githubusercontent.com:sub": "repo:john-doe/pulumi-static-website:*"
        }
      }
    }
  ]
}
```

5. **Copy the Role ARN**
   
   After saving, copy the Role ARN. It will look like:
   ```
   arn:aws:iam::123456789012:role/GitHubActionsRole
   ```
   
   You'll need this for GitHub repository variables.

---

## Part 3: Verify Configuration

### Get Your AWS Account ID

**Method 1: AWS Console**
- Click on your username in top-right corner
- Your account ID is displayed

**Method 2: AWS CLI**
```bash
aws sts get-caller-identity --query Account --output text
```

### Verify OIDC Provider

```bash
aws iam list-open-id-connect-providers
```

Should return:
```json
{
  "OpenIDConnectProviderList": [
    {
      "Arn": "arn:aws:iam::123456789012:oidc-provider/token.actions.githubusercontent.com"
    }
  ]
}
```

### Verify IAM Role

```bash
aws iam get-role --role-name GitHubActionsRole
```

---

## Part 4: Test OIDC Authentication

### Using GitHub Actions

The workflow will automatically use OIDC if configured correctly. Check the logs for:

```
Assuming role: arn:aws:iam::123456789012:role/GitHubActionsRole
Successfully assumed role
```

### Manually Test with AWS CLI

You cannot test OIDC manually easily, but you can verify the role can be assumed by checking:

```bash
aws iam get-role --role-name GitHubActionsRole
aws iam list-attached-role-policies --role-name GitHubActionsRole
```

---

## Troubleshooting OIDC

### Error: "Not authorized to perform sts:AssumeRoleWithWebIdentity"

**Causes:**
1. OIDC provider not created
2. Trust policy doesn't match repository
3. Audience is incorrect

**Solution:**
1. Verify OIDC provider exists
2. Check trust policy repository name matches exactly
3. Ensure audience is `sts.amazonaws.com`

### Error: "No identity-based policy allows the sts:AssumeRoleWithWebIdentity action"

**Solution:**
Edit the trust policy and ensure it includes:
```json
"Action": "sts:AssumeRoleWithWebIdentity"
```

### Error: "Error assuming role"

**Solution:**
Check GitHub Actions logs and verify:
1. Role ARN is correct in GitHub variables
2. Repository name matches trust policy
3. OIDC provider exists

---

## Security Best Practices

1. **Limit Repository Access**
   ```json
   "StringLike": {
     "token.actions.githubusercontent.com:sub": "repo:username/specific-repo:*"
   }
   ```

2. **Limit Branch Access**
   ```json
   "StringLike": {
     "token.actions.githubusercontent.com:sub": "repo:username/repo:ref:refs/heads/main"
   }
   ```

3. **Add Environment Condition**
   ```json
   "StringEquals": {
     "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
     "token.actions.githubusercontent.com:environment": "production"
   }
   ```

4. **Use Least Privilege**
   Create a custom policy with only required permissions instead of using `*FullAccess` policies.

---

## Custom Policy Example (Least Privilege)

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:CreateBucket",
        "s3:DeleteBucket",
        "s3:GetBucketWebsite",
        "s3:PutBucketWebsite",
        "s3:PutBucketPolicy",
        "s3:PutBucketOwnershipControls",
        "s3:PutBucketPublicAccessBlock",
        "s3:PutObject",
        "s3:GetObject",
        "s3:DeleteObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::*",
        "arn:aws:s3:::*/*"
      ]
    },
    {
      "Effect": "Allow",
      "Action": [
        "cloudfront:CreateDistribution",
        "cloudfront:GetDistribution",
        "cloudfront:UpdateDistribution",
        "cloudfront:DeleteDistribution",
        "cloudfront:CreateOriginAccessIdentity",
        "cloudfront:GetOriginAccessIdentity",
        "cloudfront:DeleteOriginAccessIdentity",
        "cloudfront:ListDistributions"
      ],
      "Resource": "*"
    }
  ]
}
```

---

## Reference Links

- [GitHub OIDC with AWS](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services)
- [AWS IAM OIDC](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html)
- [Pulumi ESC AWS OIDC](https://www.pulumi.com/docs/pulumi-cloud/esc/providers/aws-login/)
