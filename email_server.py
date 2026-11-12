"""
email_service.py

A tiny, beginner-friendly service that shows how to:
1. Render an HTML page from a Jinja2 template.
2. Build an email message using Python's built-in EmailMessage class.
3. Send that email over SMTP using aiosmtplib (an async SMTP client).

No fastapi-mail, no .env files, no config classes -- just the raw pieces
so you can see exactly how everything fits together.
"""
import os
from email.message import EmailMessage
from pathlib import Path

import aiosmtplib
from jinja2 import Environment, FileSystemLoader


class EmailService:
    def __init__(self):
        # --- Jinja2 setup ---
        # FileSystemLoader tells Jinja2 "look inside the templates/ folder
        # for .html files". Environment is the object that actually loads
        # and renders templates for us.
        templates_dir= Path(__file__).parent / "templates"
        self.jinja_env= Environment(loader=FileSystemLoader(templates_dir))

        # --- Hardcoded SMTP settings (for learning only!) ---
        # In a real app these would never be hardcoded like this.
        self.smtp_host= os.getenv("SMPT_HOST")
        self.smtp_port= int(os.getenv("SMPT_PORT", 587))  # default to 587 if not set
        self.smtp_username= os.getenv("SMPT_USERNAME")
        self.smtp_password= os.getenv("SMPT_APP_PASSWORD")  # use an "app password", not your real password
        self.from_email= os.getenv("FROM_EMAIL")

        # Hardcoded recipient, again just to keep this example simple.
        self.test_recipient= os.getenv("TEST_RECIPIENT")

    def render_template(self, template_name: str, context: dict) -> str:
        """
        Turns a .html file + a dictionary of values into a final HTML string.

        Example:
            render_template("verify_email.html", {"username": "Ada"})

        Jinja2 will:
        1. Find "verify_email.html" inside the templates/ folder.
        2. See that it starts with {% extends "base.html" %} and load base.html too.
        3. Slot verify_email.html's {% block content %} into base.html's
           matching {% block content %} placeholder.
        4. Replace every {{ variable }} (like {{ username }}) with the real
           value from the `context` dictionary.
        5. Return the final HTML as a plain Python string.
        """
        template= self.jinja_env.get_template(template_name)
        return template.render(context)

    async def send_email(self, subject: str, to_email: str, html_content: str) -> None:
        """
        Builds an EmailMessage object and sends it over SMTP with aiosmtplib.

        EmailMessage is a standard-library class that represents a single
        email: it holds the subject, sender, recipient, and body, and knows
        how to format all of that into the raw text format that email
        servers expect (called MIME).

        aiosmtplib is just an async version of Python's built-in smtplib.
        It takes the finished EmailMessage and actually connects to an SMTP
        server (like Gmail's) to send it over the network.
        """
        # 1. Create an empty email message.
        message= EmailMessage()

        # 2. Fill in the basic headers, just like you would in any email client.
        message["Subject"]= subject
        message["From"]= self.from_email
        message["To"]= to_email

        # 3. set_content() sets the *plain text* fallback body.
        #    Some email clients (or spam filters) can't display HTML,
        #    so it's good practice to always include a plain text version.
        message.set_content("This email requires an HTML-capable email client to view.")

        # 4. add_alternative() attaches the HTML version *in addition* to
        #    the plain text one. EmailMessage automatically packages both
        #    versions together (as a "multipart/alternative" email) so the
        #    recipient's email client picks whichever one it can render best.
        message.add_alternative(html_content, subtype= "html")

        # 5. Send the finished message using aiosmtplib.
        #    - hostname/port: which SMTP server to connect to.
        #    - start_tls=True: upgrade the connection to an encrypted one.
        #    - username/password: login credentials for that SMTP server.
        await aiosmtplib.send(
            message,
            hostname= self.smtp_host,
            port= self.smtp_port,
            start_tls= True,
            username= self.smtp_username,
            password= self.smtp_password,
        )