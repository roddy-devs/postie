"""Example usage of Postiee"""

from postiee import PostieClient

# Initialize client
client = PostieClient(server_token="your-postmark-server-token")

# Example 1: Send a simple email
response = client.send_email(
    from_email="support@nomadicinfluence.com",
    to="user@example.com",
    subject="Hello from Postiee",
    html_body="<h1>Hello!</h1><p>This is a test email.</p>",
    text_body="Hello! This is a test email.",
    tag="test",
    track_opens=True
)

print("Email sent:", response)

# Example 2: Send batch emails
emails = [
    {
        "From": "support@nomadicinfluence.com",
        "To": "user1@example.com",
        "Subject": "Hello User 1",
        "HtmlBody": "<p>Hello User 1</p>",
        "TextBody": "Hello User 1"
    },
    {
        "From": "support@nomadicinfluence.com",
        "To": "user2@example.com",
        "Subject": "Hello User 2",
        "HtmlBody": "<p>Hello User 2</p>",
        "TextBody": "Hello User 2"
    }
]

responses = client.send_batch(emails)
print("Batch sent:", len(responses), "emails")

# Example 3: Send template email
response = client.send_template_email(
    from_email="support@nomadicinfluence.com",
    to="user@example.com",
    template_id=123456,
    template_model={
        "name": "John Doe",
        "action_url": "https://example.com/verify",
        "company_name": "Nomadic Influence"
    },
    tag="onboarding"
)

print("Template email sent:", response)
