# GitHub Push Setup Script
# Run this script to push RuralFin project to GitHub

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  RuralFin VoiceVerify - GitHub Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
$gitInstalled = Get-Command git -ErrorAction SilentlyContinue
if (-not $gitInstalled) {
    Write-Host "ERROR: Git is not installed!" -ForegroundColor Red
    Write-Host "Please install Git from: https://git-scm.com/download/win" -ForegroundColor Yellow
    exit 1
}

Write-Host "✓ Git is installed" -ForegroundColor Green
Write-Host ""

# Get GitHub repository URL from user
Write-Host "Enter your GitHub repository URL:" -ForegroundColor Yellow
Write-Host "Example: https://github.com/YourUsername/RuralFin.git" -ForegroundColor Gray
$repoUrl = Read-Host "Repository URL"

if ([string]::IsNullOrWhiteSpace($repoUrl)) {
    Write-Host "ERROR: Repository URL cannot be empty!" -ForegroundColor Red
    Write-Host ""
    Write-Host "To create a new repository:" -ForegroundColor Cyan
    Write-Host "1. Go to https://github.com/new" -ForegroundColor White
    Write-Host "2. Repository name: RuralFin" -ForegroundColor White
    Write-Host "3. Description: Voice-first KYC and Fraud Verification System for Rural India" -ForegroundColor White
    Write-Host "4. Choose Public or Private" -ForegroundColor White
    Write-Host "5. DO NOT initialize with README (we already have one)" -ForegroundColor White
    Write-Host "6. Click 'Create repository'" -ForegroundColor White
    Write-Host "7. Copy the HTTPS URL and run this script again" -ForegroundColor White
    exit 1
}

Write-Host ""
Write-Host "Repository: $repoUrl" -ForegroundColor Green
Write-Host ""

# Initialize git if not already initialized
if (-not (Test-Path ".git")) {
    Write-Host "Initializing Git repository..." -ForegroundColor Yellow
    git init
    Write-Host "✓ Git repository initialized" -ForegroundColor Green
} else {
    Write-Host "✓ Git repository already initialized" -ForegroundColor Green
}

# Configure git user if not set
$userName = git config user.name
$userEmail = git config user.email

if ([string]::IsNullOrWhiteSpace($userName)) {
    Write-Host ""
    Write-Host "Git user not configured. Please enter your details:" -ForegroundColor Yellow
    $userName = Read-Host "Your Name"
    $userEmail = Read-Host "Your Email"
    
    git config user.name "$userName"
    git config user.email "$userEmail"
    Write-Host "✓ Git user configured" -ForegroundColor Green
}

Write-Host ""
Write-Host "Git User: $userName <$userEmail>" -ForegroundColor Green
Write-Host ""

# Add all files
Write-Host "Adding files to Git..." -ForegroundColor Yellow
git add .

# Check if there are files to commit
$status = git status --porcelain
if ([string]::IsNullOrWhiteSpace($status)) {
    Write-Host "✓ No changes to commit (repository is up to date)" -ForegroundColor Green
} else {
    # Create initial commit
    Write-Host "Creating initial commit..." -ForegroundColor Yellow
    git commit -m "Initial commit: RuralFin VoiceVerify - Voice-first KYC & Fraud Detection System

Features:
- Voice-first verification flow for rural users
- 12 Nokia Network-as-Code API integrations
- Fraud detection engine with 7 indicators
- Agent verification system
- Multilingual support (10+ Indian languages)
- Interactive dashboard for monitoring
- Complete documentation and tests

Tech Stack:
- Python 3.8+ with Flask 3.0.0
- Nokia Network-as-Code APIs (RapidAPI)
- HTML5/CSS3/JavaScript frontend
- In-memory storage (demo mode)

Hackathon ready with realistic demo responses!"
    
    Write-Host "✓ Initial commit created" -ForegroundColor Green
}

Write-Host ""

# Add remote
Write-Host "Adding GitHub remote..." -ForegroundColor Yellow
$remoteExists = git remote | Where-Object { $_ -eq "origin" }
if ($remoteExists) {
    Write-Host "Removing existing origin..." -ForegroundColor Gray
    git remote remove origin
}
git remote add origin $repoUrl
Write-Host "✓ Remote 'origin' added" -ForegroundColor Green

Write-Host ""

# Check current branch
$currentBranch = git branch --show-current
if ([string]::IsNullOrWhiteSpace($currentBranch)) {
    Write-Host "Setting default branch to 'main'..." -ForegroundColor Yellow
    git branch -M main
    $currentBranch = "main"
    Write-Host "✓ Branch set to 'main'" -ForegroundColor Green
}

Write-Host ""
Write-Host "Current branch: $currentBranch" -ForegroundColor Green
Write-Host ""

# Push to GitHub
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Ready to push to GitHub!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "This will push your code to: $repoUrl" -ForegroundColor Yellow
Write-Host ""
$confirm = Read-Host "Do you want to continue? (y/n)"

if ($confirm -eq "y" -or $confirm -eq "Y" -or $confirm -eq "yes") {
    Write-Host ""
    Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
    Write-Host "(You may need to enter your GitHub credentials)" -ForegroundColor Gray
    Write-Host ""
    
    git push -u origin $currentBranch
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "========================================" -ForegroundColor Green
        Write-Host "  ✓ Successfully pushed to GitHub!" -ForegroundColor Green
        Write-Host "========================================" -ForegroundColor Green
        Write-Host ""
        Write-Host "Your repository is now live at:" -ForegroundColor Cyan
        Write-Host $repoUrl.Replace(".git", "") -ForegroundColor White
        Write-Host ""
        Write-Host "Next steps:" -ForegroundColor Yellow
        Write-Host "1. Visit your repository on GitHub" -ForegroundColor White
        Write-Host "2. Add topics/tags: python, flask, nokia, hackathon, fintech, rural-india" -ForegroundColor White
        Write-Host "3. Enable GitHub Pages (optional) for demo" -ForegroundColor White
        Write-Host "4. Share your repository URL with judges!" -ForegroundColor White
        Write-Host ""
    } else {
        Write-Host ""
        Write-Host "ERROR: Failed to push to GitHub!" -ForegroundColor Red
        Write-Host ""
        Write-Host "Common issues:" -ForegroundColor Yellow
        Write-Host "1. Repository doesn't exist - create it on GitHub first" -ForegroundColor White
        Write-Host "2. Authentication failed - check your credentials" -ForegroundColor White
        Write-Host "3. Repository not empty - use 'git push -f origin main' to force push" -ForegroundColor White
        Write-Host ""
    }
} else {
    Write-Host ""
    Write-Host "Push cancelled. Your local repository is ready." -ForegroundColor Yellow
    Write-Host "Run 'git push -u origin $currentBranch' when ready to push." -ForegroundColor Gray
    Write-Host ""
}

Write-Host ""
Write-Host "Git Commands Reference:" -ForegroundColor Cyan
Write-Host "  git status          - Check repository status" -ForegroundColor Gray
Write-Host "  git add .           - Stage all changes" -ForegroundColor Gray
Write-Host "  git commit -m 'msg' - Commit changes" -ForegroundColor Gray
Write-Host "  git push            - Push to GitHub" -ForegroundColor Gray
Write-Host ""
