variable "aws_region" {
  description = "AWS Region to deploy resources"
  default = "us-east-1"
}
variable "upload_bucket_name" {
  description = "Name of the s3 bucket to upload files"
  type = string
}
variable "frontend_bucket_name" {
  description = "Name of the s3 bucket for frontend files"
  type = string
}
variable "cloudfront_price_class" {
  description = "Name of the s3 bucket bucket to upload files"
  type = string
  default = "PriceClass_100"
}
variable "notification_email" {
  description = "Email address to receive file upload notification"
  type = string
}