#!/bin/bash

PROJECT_NAME="credit-approval-system"

echo "Creating project structure..."

# Root
mkdir -p $PROJECT_NAME
cd $PROJECT_NAME || exit

# Core files
touch docker-compose.yml Dockerfile .env .gitignore requirements.txt README.md manage.py

# Config folder
mkdir -p config
touch config/__init__.py
touch config/settings.py
touch config/urls.py
touch config/asgi.py
touch config/wsgi.py
touch config/celery.py

# Apps folder
mkdir -p apps/customers/migrations
mkdir -p apps/loans/migrations
mkdir -p apps/eligibility

touch apps/__init__.py

# Customers app
touch apps/customers/__init__.py
touch apps/customers/models.py
touch apps/customers/serializers.py
touch apps/customers/views.py
touch apps/customers/urls.py
touch apps/customers/services.py
touch apps/customers/admin.py
touch apps/customers/migrations/__init__.py

# Loans app
touch apps/loans/__init__.py
touch apps/loans/models.py
touch apps/loans/serializers.py
touch apps/loans/views.py
touch apps/loans/urls.py
touch apps/loans/services.py
touch apps/loans/admin.py
touch apps/loans/migrations/__init__.py

# Eligibility logic folder
touch apps/eligibility/__init__.py
touch apps/eligibility/credit_score.py
touch apps/eligibility/emi.py
touch apps/eligibility/rules.py

# Tasks folder
mkdir -p tasks
touch tasks/__init__.py
touch tasks/data_ingestion.py

# Scripts folder
mkdir -p scripts
touch scripts/wait_for_db.sh

# Data folder
mkdir -p data
touch data/customer_data.xlsx
touch data/loan_data.xlsx

# Tests folder
mkdir -p tests
touch tests/__init__.py
touch tests/test_customers.py
touch tests/test_loans.py
touch tests/test_eligibility.py

echo "Project structure created successfully 🚀"