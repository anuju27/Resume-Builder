#!/bin/bash

# Resume Builder - Quick Heroku Deployment Script
# This script automates the deployment to Heroku
# Usage: bash deploy-heroku.sh

set -e

echo "╔════════════════════════════════════════════════════════╗"
echo "║   Resume Builder - Heroku Deployment Script          ║"
echo "║                                                        ║"
echo "║   This script will deploy your app to Heroku          ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Check if Heroku CLI is installed
if ! command -v heroku &> /dev/null; then
    echo "❌ Heroku CLI is not installed!"
    echo "Install it with: brew tap heroku/brew && brew install heroku"
    exit 1
fi

echo "✅ Heroku CLI found"
echo ""

# Step 1: Create Procfile
echo "📝 Step 1: Creating Procfile..."
if [ ! -f "Procfile" ]; then
    echo "web: gunicorn app:app" > Procfile
    echo "✅ Procfile created"
else
    echo "✅ Procfile already exists"
fi

# Step 2: Install Gunicorn
echo ""
echo "📦 Step 2: Installing Gunicorn..."
pip install gunicorn
echo "✅ Gunicorn installed"

# Step 3: Update requirements.txt
echo ""
echo "📝 Step 3: Updating requirements.txt..."
pip freeze > requirements.txt
echo "✅ requirements.txt updated"

# Step 4: Login to Heroku
echo ""
echo "🔐 Step 4: Logging into Heroku..."
heroku login
echo "✅ Logged into Heroku"

# Step 5: Create app
echo ""
echo "🚀 Step 5: Creating Heroku app..."
read -p "Enter app name (or press Enter for random): " app_name
if [ -z "$app_name" ]; then
    heroku create
else
    heroku create $app_name
fi
echo "✅ Heroku app created"

# Step 6: Commit changes
echo ""
echo "📝 Step 6: Committing changes..."
git add Procfile requirements.txt
git commit -m "Add Heroku deployment configuration" || true
echo "✅ Changes committed"

# Step 7: Push to Heroku
echo ""
echo "🚀 Step 7: Deploying to Heroku..."
git push heroku main
echo "✅ Deployed successfully!"

# Step 8: Open app
echo ""
echo "🌐 Step 8: Opening your app..."
heroku open
echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║              ✅ DEPLOYMENT SUCCESSFUL!                ║"
echo "║                                                        ║"
echo "║  Your Resume Builder is now live!                     ║"
echo "║  Check the URL shown in your browser                  ║"
echo "║                                                        ║"
echo "║  Useful commands:                                      ║"
echo "║  - View logs: heroku logs --tail                      ║"
echo "║  - Open app: heroku open                              ║"
echo "║  - Restart: heroku restart                            ║"
echo "║  - View domains: heroku domains                       ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""
