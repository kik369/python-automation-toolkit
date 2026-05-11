"""
3. Email Template Generator
Generate professional email templates for common business scenarios.
Outputs formatted text or HTML emails ready to send.

Usage:
    python email_templates.py --type followup --recipient "John Smith" --company "Acme Corp"
    python email_templates.py --type cold_outreach --recipient "Jane Doe" --company "TechCo" --role "CTO"
    python email_templates.py --type meeting_request --recipient "Bob" --date "2026-05-15" --time "2:00 PM"
    python email_templates.py --list
"""

import argparse
import sys
from datetime import datetime, timedelta


TEMPLATES = {
    "followup": {
        "subject": "Following up on our conversation",
        "body": """Hi {recipient},

I hope you're doing well. I wanted to follow up on our {context} from {days_ago} days ago.

I'm still very interested in {topic} and would love to continue the conversation when you have a moment.

Is there a time next week that works for a quick call? I'm generally available {availability}.

Best regards,
{sender}"""
    },
    "cold_outreach": {
        "subject": "Quick question about {company}",
        "body": """Hi {recipient},

I came across {company} and was impressed by {achievement}. As {role}, you're likely focused on {pain_point}.

I help companies like yours {value_proposition}. Specifically, we've helped similar organizations:

- Benefit 1: Quantifiable result
- Benefit 2: Quantifiable result  
- Benefit 3: Quantifiable result

Would you be open to a 15-minute call next week to explore if this could be relevant for {company}?

Best,
{sender}"""
    },
    "meeting_request": {
        "subject": "Meeting request - {topic}",
        "body": """Hi {recipient},

I'd like to schedule a meeting to discuss {topic}.

Proposed time: {date} at {time}
Duration: {duration} minutes
Location: {location}

Please let me know if this works or suggest an alternative time.

Looking forward to our discussion.

Best regards,
{sender}"""
    },
    "project_update": {
        "subject": "Project Update: {project_name} - {date}",
        "body": """Hi {recipient},

Here's the weekly update on {project_name}:

COMPLETED:
- {completed_1}
- {completed_2}

IN PROGRESS:
- {in_progress_1}
- {in_progress_2}

BLOCKERS/RISKS:
- {blockers}

NEXT WEEK:
- {next_week_1}
- {next_week_2}

Please let me know if you have any questions.

Best,
{sender}"""
    },
    "thank_you": {
        "subject": "Thank you - {recipient}",
        "body": """Hi {recipient},

Thank you for {reason}. I truly appreciate your {quality}.

{specific_detail}

I look forward to {next_step}.

Warm regards,
{sender}"""
    },
    "invoice_reminder": {
        "subject": "Payment Reminder: Invoice {invoice_number}",
        "body": """Hi {recipient},

This is a friendly reminder that Invoice {invoice_number} for {amount} was due on {due_date}.

If you've already processed this payment, please disregard this message. Otherwise, please arrange payment at your earliest convenience.

Payment details:
- Amount: {amount}
- Invoice: {invoice_number}
- Due date: {due_date}

Please don't hesitate to reach out if you have any questions.

Best regards,
{sender}"""
    }
}


def list_templates():
    """List all available templates."""
    print("\nAvailable email templates:\n")
    for name, template in TEMPLATES.items():
        print(f"  {name:20s} - {template['subject']}")
    print()


def generate_email(template_name: str, **kwargs) -> dict:
    """Generate an email from a template."""
    if template_name not in TEMPLATES:
        print(f"Unknown template: {template_name}")
        list_templates()
        sys.exit(1)
    
    template = TEMPLATES[template_name]
    subject = template["subject"]
    body = template["body"]
    
    # Set defaults
    defaults = {
        "recipient": "[Recipient Name]",
        "sender": "[Your Name]",
        "context": "recent conversation",
        "days_ago": "3",
        "topic": "this",
        "availability": "Tuesday-Thursday mornings",
        "company": "[Company]",
        "achievement": "your recent work",
        "role": "a leader",
        "pain_point": "operational efficiency",
        "value_proposition": "streamline their workflows",
        "date": "[Date]",
        "time": "[Time]",
        "duration": "30",
        "location": "Video call",
        "project_name": "[Project]",
        "completed_1": "Completed task A",
        "completed_2": "Completed task B",
        "in_progress_1": "Working on task C",
        "in_progress_2": "Working on task D",
        "blockers": "None currently",
        "next_week_1": "Start task E",
        "next_week_2": "Review deliverables",
        "reason": "your time",
        "quality": "time and consideration",
        "specific_detail": "",
        "next_step": "working together",
        "invoice_number": "[Invoice #]",
        "amount": "[Amount]",
        "due_date": "[Due Date]",
    }
    
    # Merge kwargs over defaults
    context = {**defaults, **kwargs}
    
    # Get current date
    context["date"] = datetime.now().strftime("%Y-%m-%d")
    
    # Format
    subject_formatted = subject.format(**context)
    body_formatted = body.format(**context)
    
    return {"subject": subject_formatted, "body": body_formatted}


def main():
    parser = argparse.ArgumentParser(description='Generate professional email templates')
    parser.add_argument('--list', action='store_true', help='List available templates')
    parser.add_argument('--type', choices=list(TEMPLATES.keys()), help='Template type')
    parser.add_argument('--recipient', help='Recipient name')
    parser.add_argument('--company', help='Company name')
    parser.add_argument('--role', help='Recipient role')
    parser.add_argument('--sender', help='Sender name')
    parser.add_argument('--date', help='Meeting date')
    parser.add_argument('--time', help='Meeting time')
    parser.add_argument('--topic', help='Meeting/project topic')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    
    if args.list:
        list_templates()
        return
    
    if not args.type:
        parser.print_help()
        sys.exit(1)
    
    kwargs = {k: v for k, v in vars(args).items() if v is not None and k != 'type' and k != 'json'}
    
    email = generate_email(args.type, **kwargs)
    
    if args.json:
        import json
        print(json.dumps(email, indent=2))
    else:
        print(f"\n{'='*60}")
        print(f"Subject: {email['subject']}")
        print(f"{'='*60}")
        print()
        print(email['body'])
        print()
        print(f"{'='*60}\n")


if __name__ == '__main__':
    main()
