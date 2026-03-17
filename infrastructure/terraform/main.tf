terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "passport-booking-terraform-state"
    key            = "terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "passport-booking-terraform-locks"
  }
}

provider "aws" {
  region = var.aws_region
}

variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "prod"
}

variable "ses_domain_name" {
  description = "SES domain identity"
  type        = string
}

variable "rds_password" {
  description = "RDS master password"
  type        = string
  sensitive   = true
}

variable "jwt_secret" {
  description = "JWT secret"
  type        = string
  sensitive   = true
}

# VPC and networking
resource "aws_vpc" "main" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name        = "passport-booking-vpc"
    Environment = var.environment
  }
}

resource "aws_internet_gateway" "main" {
  vpc_id = aws_vpc.main.id
  tags = {
    Name = "passport-booking-igw"
  }
}

resource "aws_subnet" "public_a" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "10.0.1.0/24"
  availability_zone       = "${var.aws_region}a"
  map_public_ip_on_launch = true

  tags = {
    Name = "public-a"
  }
}

resource "aws_subnet" "private_a" {
  vpc_id            = aws_vpc.main.id
  cidr_block        = "10.0.2.0/24"
  availability_zone = "${var.aws_region}a"

  tags = {
    Name = "private-a"
  }
}

resource "aws_route_table" "public" {
  vpc_id = aws_vpc.main.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.main.id
  }

  tags = {
    Name = "public-rt"
  }
}

resource "aws_route_table_association" "public_a" {
  subnet_id      = aws_subnet.public_a.id
  route_table_id = aws_route_table.public.id
}

# Security groups
resource "aws_security_group" "lambda_sg" {
  name        = "lambda-sg"
  description = "Security group for Lambda functions"
  vpc_id      = aws_vpc.main.id

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "lambda-sg"
  }
}

resource "aws_security_group" "rds_sg" {
  name        = "rds-sg"
  description = "Security group for RDS"
  vpc_id      = aws_vpc.main.id

  ingress {
    from_port       = 5432
    to_port         = 5432
    protocol        = "tcp"
    security_groups = [aws_security_group.lambda_sg.id]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "rds-sg"
  }
}

# IAM role for Lambda
resource "aws_iam_role" "lambda_execution" {
  name = "lambda-execution"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "lambda_basic" {
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
  role       = aws_iam_role.lambda_execution.name
}

resource "aws_iam_role_policy" "lambda_policy" {
  name = "lambda-policy"
  role = aws_iam_role.lambda_execution.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "sqs:*",
          "ses:SendEmail",
          "ses:SendTemplatedEmail",
          "rds:*"
        ]
        Resource = "*"
      }
    ]
  })
}

# SQS FIFO Queue
resource "aws_sqs_queue" "sqs_fifo" {
  name                        = "passport-booking-sqs.fifo"
  fifo_queue                  = true
  content_based_deduplication = true
  visibility_timeout_seconds  = 300

  tags = {
    Environment = var.environment
  }
}

# RDS PostgreSQL
resource "aws_db_subnet_group" "main" {
  name       = "passport-booking-db-subnet-group"
  subnet_ids = [aws_subnet.private_a.id]

  tags = {
    Name = "passport-booking-db-subnet-group"
  }
}

resource "aws_db_instance" "postgres" {
  identifier     = "passport-booking-db"
  engine         = "postgres"
  engine_version = "15.3"
  instance_class = "db.t3.micro"

  allocated_storage     = 20
  max_allocated_storage = 100
  storage_encrypted     = true

  db_name  = "passport_booking"
  username = "passport"
  password = var.rds_password

  vpc_security_group_ids = [aws_security_group.rds_sg.id]
  db_subnet_group_name   = aws_db_subnet_group.main.name

  backup_retention_period = 7
  backup_window          = "03:00-04:00"
  maintenance_window     = "sun:04:00-sun:05:00"

  skip_final_snapshot = true

  tags = {
    Name        = "passport-booking-postgres"
    Environment = var.environment
  }
}

# Lambda functions
resource "aws_lambda_function" "passport_api" {
  filename         = "passport-api.zip"
  function_name    = "passport-api"
  role            = aws_iam_role.lambda_execution.arn
  handler         = "main.handler"
  source_code_hash = filebase64sha256("passport-api.zip")
  runtime         = "python3.11"
  timeout         = 30
  memory_size     = 512

  environment {
    variables = {
      DATABASE_URL = "postgresql://passport:${var.rds_password}@${aws_db_instance.postgres.endpoint}/passport_booking"
      JWT_SECRET   = var.jwt_secret
      AWS_REGION   = var.aws_region
      SES_REGION   = var.aws_region
    }
  }

  vpc_config {
    subnet_ids         = [aws_subnet.private_a.id]
    security_group_ids = [aws_security_group.lambda_sg.id]
  }

  depends_on = [aws_iam_role_policy_attachment.lambda_basic]
}

resource "aws_lambda_function" "booking_worker" {
  filename         = "booking-worker.zip"
  function_name    = "booking-worker"
  role            = aws_iam_role.lambda_execution.arn
  handler         = "worker.handler"
  source_code_hash = filebase64sha256("booking-worker.zip")
  runtime         = "python3.11"
  timeout         = 300
  memory_size     = 256

  environment {
    variables = {
      AWS_REGION = var.aws_region
      SES_REGION = var.aws_region
    }
  }

  vpc_config {
    subnet_ids         = [aws_subnet.private_a.id]
    security_group_ids = [aws_security_group.lambda_sg.id]
  }

  depends_on = [aws_iam_role_policy_attachment.lambda_basic]
}

# SQS trigger for worker
resource "aws_lambda_event_source_mapping" "worker_mapping" {
  event_source_arn = aws_sqs_queue.sqs_fifo.arn
  function_name    = aws_lambda_function.booking_worker.arn
  enabled          = true
}

# SES domain
resource "aws_ses_domain_identity" "domain" {
  domain = var.ses_domain_name
}

resource "aws_route53_zone" "main" {
  count = var.ses_domain_name != "" ? 1 : 0
  name  = var.ses_domain_name
}

resource "aws_route53_record" "ses_verification" {
  count   = var.ses_domain_name != "" ? 1 : 0
  zone_id = aws_route53_zone.main[0].zone_id
  name    = "_amazonses.${var.ses_domain_name}"
  type    = "TXT"
  ttl     = "300"
  records = [aws_ses_domain_identity.domain.verification_token]
}

# CloudWatch log groups
resource "aws_cloudwatch_log_group" "passport_api" {
  name              = "/aws/lambda/passport-api"
  retention_in_days = 14
}

resource "aws_cloudwatch_log_group" "booking_worker" {
  name              = "/aws/lambda/booking-worker"
  retention_in_days = 14
}

# Local fallback Docker Postgres
resource "null_resource" "docker_postgres" {
  count = var.rds_password == "local_fallback" ? 1 : 0

  provisioner "local-exec" {
    command = <<EOF
      cd /workspace
      cat > infra/docker-compose.yml <<'DOC'
version: "3.9"
services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_USER: passport
      POSTGRES_PASSWORD: localpass
      POSTGRES_DB: passport_booking
    ports:
      - "5432:5432"
    networks:
      - app

networks:
  app:
    driver: bridge
DOC
      echo "Local postgres setup complete - run 'docker compose up'"
