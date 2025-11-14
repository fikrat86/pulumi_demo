"""AWS S3 static website with CloudFront CDN using Pulumi"""
import pulumi
import pulumi_aws as aws
import json
import mimetypes
import os

# Create an S3 bucket for hosting the static website
bucket = aws.s3.Bucket(
    "website-bucket",
    website=aws.s3.BucketWebsiteArgs(
        index_document="index.html",
        error_document="error.html",
    ),
    tags={
        "Name": "Static Website Bucket",
        "Environment": "Lab",
    }
)

# Set bucket ownership controls
ownership_controls = aws.s3.BucketOwnershipControls(
    "ownership-controls",
    bucket=bucket.id,
    rule=aws.s3.BucketOwnershipControlsRuleArgs(
        object_ownership="BucketOwnerPreferred",
    )
)

# Disable block public access for the bucket
public_access_block = aws.s3.BucketPublicAccessBlock(
    "public-access-block",
    bucket=bucket.id,
    block_public_acls=False,
    block_public_policy=False,
    ignore_public_acls=False,
    restrict_public_buckets=False,
)

# Create CloudFront Origin Access Identity
origin_access_identity = aws.cloudfront.OriginAccessIdentity(
    "website-oai",
    comment="OAI for static website"
)

# Create bucket policy to allow CloudFront access
bucket_policy = aws.s3.BucketPolicy(
    "bucket-policy",
    bucket=bucket.id,
    policy=pulumi.Output.all(bucket.arn, origin_access_identity.iam_arn).apply(
        lambda args: json.dumps({
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Sid": "CloudFrontRead",
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": args[1]
                    },
                    "Action": "s3:GetObject",
                    "Resource": f"{args[0]}/*"
                }
            ]
        })
    ),
    opts=pulumi.ResourceOptions(depends_on=[public_access_block, ownership_controls])
)

# Upload static website files
website_dir = "website"
content_types = {
    ".html": "text/html",
    ".css": "text/css",
    ".js": "application/javascript",
    ".json": "application/json",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
}

# Upload files from website directory
for root, dirs, files in os.walk(website_dir):
    for file in files:
        file_path = os.path.join(root, file)
        relative_path = os.path.relpath(file_path, website_dir)
        # Normalize path for S3 (use forward slashes)
        s3_key = relative_path.replace("\\", "/")
        
        # Determine content type
        _, ext = os.path.splitext(file)
        content_type = content_types.get(ext, "application/octet-stream")
        
        # Upload file to S3
        obj = aws.s3.BucketObject(
            f"website-{s3_key.replace('/', '-').replace('.', '-')}",
            bucket=bucket.id,
            key=s3_key,
            source=pulumi.FileAsset(file_path),
            content_type=content_type,
            opts=pulumi.ResourceOptions(depends_on=[bucket_policy])
        )

# Create CloudFront distribution
cdn = aws.cloudfront.Distribution(
    "website-cdn",
    enabled=True,
    is_ipv6_enabled=True,
    default_root_object="index.html",
    origins=[
        aws.cloudfront.DistributionOriginArgs(
            origin_id=bucket.arn,
            domain_name=bucket.bucket_regional_domain_name,
            s3_origin_config=aws.cloudfront.DistributionOriginS3OriginConfigArgs(
                origin_access_identity=origin_access_identity.cloudfront_access_identity_path,
            ),
        )
    ],
    default_cache_behavior=aws.cloudfront.DistributionDefaultCacheBehaviorArgs(
        target_origin_id=bucket.arn,
        viewer_protocol_policy="redirect-to-https",
        allowed_methods=["GET", "HEAD", "OPTIONS"],
        cached_methods=["GET", "HEAD"],
        forwarded_values=aws.cloudfront.DistributionDefaultCacheBehaviorForwardedValuesArgs(
            query_string=False,
            cookies=aws.cloudfront.DistributionDefaultCacheBehaviorForwardedValuesCookiesArgs(
                forward="none",
            ),
        ),
        min_ttl=0,
        default_ttl=3600,
        max_ttl=86400,
        compress=True,
    ),
    price_class="PriceClass_100",
    restrictions=aws.cloudfront.DistributionRestrictionsArgs(
        geo_restriction=aws.cloudfront.DistributionRestrictionsGeoRestrictionArgs(
            restriction_type="none",
        ),
    ),
    viewer_certificate=aws.cloudfront.DistributionViewerCertificateArgs(
        cloudfront_default_certificate=True,
    ),
    custom_error_responses=[
        aws.cloudfront.DistributionCustomErrorResponseArgs(
            error_code=404,
            response_code=404,
            response_page_path="/error.html",
            error_caching_min_ttl=300,
        )
    ],
    tags={
        "Name": "Static Website CDN",
        "Environment": "Lab",
    }
)

# Export the URLs
pulumi.export("bucket_name", bucket.id)
pulumi.export("bucket_website_url", bucket.website_endpoint)
pulumi.export("cloudfront_url", cdn.domain_name)
pulumi.export("cloudfront_distribution_id", cdn.id)
pulumi.export("website_url", pulumi.Output.concat("https://", cdn.domain_name))
