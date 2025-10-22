import json
import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
# logger to log or console the error cleanly and more efficiently 
# hanlde_error to handle the errors model efficiently
from utils.logger import get_logger
from utils.error_handler import handle_error

logger = get_logger(__name__)

class EmailAgent:
    def __init__(self):
        # Try environment variable first, then config file
        self.api_key = os.getenv("SENDGRID_API_KEY")
        if not self.api_key:
            try:
                with open("config/api_config.json", "r") as f:
                    self.config = json.load(f)
                self.api_key = self.config["email_service"]["api_key"]
            except Exception as e:
                logger.error("Failed to load email config from file")
        
        
        self.from_email = "222kashafnaveed@gmail.com" 
        

    def send_email(self, to_email="111kashafnaveed@gmail.com", subject="Action Confirmation", message="Task completed."):
        try:
            # if API key is not configured
            if not self.api_key:
                error_msg = "SendGrid API key not configured"
                logger.error(error_msg)
                return {"status": "error", "message": error_msg}
            
            # Email sending details
            sg = SendGridAPIClient(self.api_key)
            mail = Mail(
                from_email=self.from_email,  
                to_emails=to_email,
                subject=subject,
                html_content=message
            )
            
            response = sg.send(mail)
            logger.info(f"Email sent successfully from {self.from_email} to {to_email}")
            # success return
            return {
                "status": "success", 
                "code": response.status_code,
                "message": f"Email sent successfully to {to_email}",
                "from_email": self.from_email,
                "to_email": to_email
            }
            
        except Exception as e:
            error_result = handle_error(e, "EmailAgent")
            logger.error(f"Failed to send email from {self.from_email}: {str(e)}")
            return error_result