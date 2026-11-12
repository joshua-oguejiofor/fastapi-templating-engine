"""
main.py

A minimal FastAPI app with a single endpoint that sends a test
"verify your email" message using EmailService.
"""

from fastapi import FastAPI

from email_server import EmailService

app= FastAPI()

# Create one shared instance of our email service.
email_service= EmailService()


@app.post("/send-test-email")
async def send_test_email():
    """
    Hitting this endpoint will:
    1. Render the verify_email.html template with some sample data.
    2. Send that rendered HTML as an email to the hardcoded test recipient.
    """

    # Step 1: Render the HTML template into a plain string.
    # This fills {{ username }} and {{ verify_link }} inside
    # verify_email.html (which itself extends base.html).
    html_content= email_service.render_template(
        "verify_email.html",
        {
            "username": "joshua",
            "verify_link": "https://example.com/verify?token=abc123",
        },
    )

    # Step 2: Send the rendered HTML as an email.
    await email_service.send_email(
        subject= "Please verify your email",
        to_email= email_service.test_recipient,
        html_content= html_content,
    )

    return {"message": f"Test email sent to {email_service.test_recipient}"}