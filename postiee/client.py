"""Postie client for Postmark API"""

import requests
from typing import Optional, Dict, Any, List
from .exceptions import PostieAPIError, PostieError


class PostieClient:
    """Minimal client for Postmark API"""
    
    BASE_URL = "https://api.postmarkapp.com"
    
    def __init__(self, server_token: str, timeout: int = 30):
        """
        Initialize Postie client
        
        Args:
            server_token: Postmark server API token
            timeout: Request timeout in seconds (default: 30)
        """
        if not server_token:
            raise PostieError("server_token is required")
        
        self.server_token = server_token
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "Content-Type": "application/json",
            "X-Postmark-Server-Token": server_token
        })
    
    def _request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make API request"""
        url = f"{self.BASE_URL}{endpoint}"
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                json=data,
                timeout=self.timeout
            )
            
            if response.status_code >= 400:
                error_data = response.json() if response.content else {}
                raise PostieAPIError(
                    message=error_data.get("Message", "Unknown error"),
                    error_code=error_data.get("ErrorCode"),
                    status_code=response.status_code
                )
            
            return response.json()
            
        except requests.RequestException as e:
            raise PostieError(f"Request failed: {str(e)}")
    
    def send_email(
        self,
        from_email: str,
        to: str,
        subject: str,
        html_body: Optional[str] = None,
        text_body: Optional[str] = None,
        cc: Optional[str] = None,
        bcc: Optional[str] = None,
        reply_to: Optional[str] = None,
        tag: Optional[str] = None,
        metadata: Optional[Dict[str, str]] = None,
        track_opens: Optional[bool] = None,
        track_links: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Send a single email
        
        Args:
            from_email: Sender email address
            to: Recipient email address
            subject: Email subject
            html_body: HTML email body
            text_body: Plain text email body
            cc: CC recipients (comma-separated)
            bcc: BCC recipients (comma-separated)
            reply_to: Reply-To address
            tag: Tag for categorizing emails
            metadata: Custom metadata dictionary
            track_opens: Enable open tracking
            track_links: Link tracking ("None", "HtmlAndText", "HtmlOnly", "TextOnly")
        
        Returns:
            API response dictionary
        """
        if not html_body and not text_body:
            raise PostieError("Either html_body or text_body is required")
        
        payload = {
            "From": from_email,
            "To": to,
            "Subject": subject,
        }
        
        if html_body:
            payload["HtmlBody"] = html_body
        if text_body:
            payload["TextBody"] = text_body
        if cc:
            payload["Cc"] = cc
        if bcc:
            payload["Bcc"] = bcc
        if reply_to:
            payload["ReplyTo"] = reply_to
        if tag:
            payload["Tag"] = tag
        if metadata:
            payload["Metadata"] = metadata
        if track_opens is not None:
            payload["TrackOpens"] = track_opens
        if track_links:
            payload["TrackLinks"] = track_links
        
        return self._request("POST", "/email", payload)
    
    def send_batch(self, emails: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Send multiple emails in a batch
        
        Args:
            emails: List of email dictionaries (same format as send_email args)
        
        Returns:
            List of API response dictionaries
        """
        if not emails:
            raise PostieError("emails list cannot be empty")
        
        if len(emails) > 500:
            raise PostieError("Maximum 500 emails per batch")
        
        return self._request("POST", "/email/batch", emails)
    
    def send_template_email(
        self,
        from_email: str,
        to: str,
        template_id: int,
        template_model: Dict[str, Any],
        cc: Optional[str] = None,
        bcc: Optional[str] = None,
        reply_to: Optional[str] = None,
        tag: Optional[str] = None,
        metadata: Optional[Dict[str, str]] = None,
        track_opens: Optional[bool] = None,
        track_links: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Send email using a Postmark template
        
        Args:
            from_email: Sender email address
            to: Recipient email address
            template_id: Postmark template ID
            template_model: Template variables dictionary
            cc: CC recipients (comma-separated)
            bcc: BCC recipients (comma-separated)
            reply_to: Reply-To address
            tag: Tag for categorizing emails
            metadata: Custom metadata dictionary
            track_opens: Enable open tracking
            track_links: Link tracking ("None", "HtmlAndText", "HtmlOnly", "TextOnly")
        
        Returns:
            API response dictionary
        """
        payload = {
            "From": from_email,
            "To": to,
            "TemplateId": template_id,
            "TemplateModel": template_model,
        }
        
        if cc:
            payload["Cc"] = cc
        if bcc:
            payload["Bcc"] = bcc
        if reply_to:
            payload["ReplyTo"] = reply_to
        if tag:
            payload["Tag"] = tag
        if metadata:
            payload["Metadata"] = metadata
        if track_opens is not None:
            payload["TrackOpens"] = track_opens
        if track_links:
            payload["TrackLinks"] = track_links
        
        return self._request("POST", "/email/withTemplate", payload)
