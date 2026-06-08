# EC2 Sentinel — Real-Time Brute-Force Detection & Auto-Quarantine

A fully automated cloud security system that detects SSH brute-force 
attacks on AWS EC2 in real time and quarantines the attacker instantly.

## Architecture

Attacker → EC2 → CloudWatch Logs → Metric Filter → CloudWatch Alarm → SNS → Lambda → Quarantine SG

## How It Works

1. CloudWatch Agent streams EC2 auth logs in real time
2. Metric Filter detects repeated "Invalid user" SSH attempts
3. CloudWatch Alarm triggers when 5+ failures hit in 60 seconds
4. SNS fires an immediate email alert
5. Lambda auto-isolates the instance into a zero-inbound Security Group

## AWS Services Used

- EC2
- CloudWatch Logs & Metric Filters
- CloudWatch Alarms
- SNS
- Lambda (Python 3.12)
- IAM
- Security Groups

## Project Structure

ec2-sentinel/
├── lambda/
│   └── quarantine_ec2.py       # Lambda auto-quarantine function
├── cloudwatch-agent-config.json # CloudWatch agent config
├── screenshots/                 # Project demo screenshots
└── README.md

## Setup Guide

### 1. Launch EC2
- Amazon Linux 2023, t2.micro
- Allow SSH inbound on port 22

### 2. Create Quarantine Security Group
- No inbound rules
- Same VPC as EC2

### 3. Install CloudWatch Agent on EC2
```bash
sudo yum install amazon-cloudwatch-agent -y
sudo yum install rsyslog -y
sudo systemctl start rsyslog
sudo systemctl enable rsyslog
```

### 4. Deploy Lambda Function
- Runtime: Python 3.12
- IAM Role: AmazonEC2FullAccess + AWSLambdaBasicExecutionRole
- Paste code from lambda/quarantine_ec2.py

### 5. Create SNS Topic
- Subscribe your email
- Add Lambda subscription

### 6. Create CloudWatch Alarm
- Metric: FailedSSHAttempts
- Threshold: >= 5 in 1 minute
- Actions: SNS topic

## Demo Screenshots

### Attack Simulation
![Attack](screenshots/01-attack-simulation.png)

### CloudWatch Logs
![Logs](screenshots/02-cloudwatch-logs.png)

### Alarm Triggered
![Alarm](screenshots/03-alarm-in-alarm.png)

### Email Alert
![Email](screenshots/04-email-alert.png)

### EC2 Quarantined
![Quarantine](screenshots/05-ec2-quarantined.png)

### Lambda Execution
![Lambda](screenshots/06-lambda-execution.png)

## Key Learnings

- AWS Security Groups are allow-only — real quarantine means isolating 
  the instance into a deny-all SG
- CloudWatch Metric Filters can replace expensive third-party monitoring 
  tools for many detection use cases
- Automated incident response closes the gap between detection and 
  containment from hours to seconds

## Author

Shaurya Chauhan | [LinkedIn](https://linkedin.com/in/shaurya-chauhan-sam16)
