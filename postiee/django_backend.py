"""Django email backend for Postie"""

from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail import EmailMultiAlternatives
from .client import PostieClient
from .exceptions import PostieError


class PostieEmailBackend(BaseEmailBackend):
    """Django email backend using Postie/Postmark"""
    
    def __init__(self, fail_silently=False, **kwargs):
        super().__init__(fail_silently=fail_silently, **kwargs)
        
        server_token = getattr(settings, 'POSTMARK_SERVER_TOKEN', None)
        if not server_token:
            raise PostieError("POSTMARK_SERVER_TOKEN setting is required")
        
        self.client = PostieClient(server_token=server_token)
    
    def send_messages(self, email_messages):
        """Send one or more EmailMessage objects"""
        if not email_messages:
            return 0
        
        sent_count = 0
        
        for message in email_messages:
            try:
                self._send(message)
                sent_count += 1
            except Exception as e:
                if not self.fail_silently:
                    raise
        
        return sent_count
    
    def _send(self, message):
        """Send a single email message"""
        # Get HTML body if available
        html_body = None
        if isinstance(message, EmailMultiAlternatives):
            for content, mimetype in message.alternatives:
                if mimetype == 'text/html':
                    html_body = content
                    break
        
        # Prepare recipients
        to = ', '.join(message.to) if message.to else None
        cc = ', '.join(message.cc) if message.cc else None
        bcc = ', '.join(message.bcc) if message.bcc else None
        
        # Send via Postie
        self.client.send_email(
            from_email=message.from_email,
            to=to,
            subject=message.subject,
            html_body=html_body,
            text_body=message.body if message.body else None,
            cc=cc,
            bcc=bcc,
            reply_to=message.reply_to[0] if message.reply_to else None,
        )
