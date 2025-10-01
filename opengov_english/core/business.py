class Business:
    """Business email templates and phone phrases in US English."""

    def email_template(self, purpose: str = "meeting") -> dict[str, str]:
        templates = {
            "meeting": {
                "subject": "Meeting request",
                "body": "Hello {name},\n\nWould you be available to meet on {date} at {time}? Please let me know what works best.\n\nBest regards,\n{sender}",
                "signoff": "Best regards,\n{sender}\n{title}\n{company}",
            },
            "follow_up": {
                "subject": "Following up on our previous conversation",
                "body": "Hello {name},\n\nI'm following up regarding {topic}. Please let me know if you have any updates.\n\nSincerely,\n{sender}",
                "signoff": "Sincerely,\n{sender}",
            },
        }
        return templates.get(purpose, templates["meeting"])

    def phone_phrases(self) -> dict[str, str]:
        return {
            "intro": "Hi, this is {name} from {company}.",
            "ask_availability": "Is now a good time to talk?",
            "request": "I'd like to discuss {topic}.",
            "closing": "Thanks for your time. Have a great day!",
        }
