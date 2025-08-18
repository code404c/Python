import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.header import Header
import socket

class EmailSender:
    def __init__(self, mail_user, mail_pass):
        self.mail_user = mail_user
        mail_domain = mail_user.split('@')[-1]
        if mail_domain in ['qq.com', '163.com']:
            self.mail_host = f"smtp.{mail_domain}"
        else:
            raise ValueError("不是支持的邮箱")
        self.hostname = socket.gethostname()
        self.sender = mail_user
        self.mail_pass = mail_pass


    def __is_valid_email(self, email):
        import re
        pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
        return re.match(pattern, email) is not None

    def send_mail(self, receivers, title, content, attachments=None):
        for receiver in receivers:
            if not self.__is_valid_email(receiver):
                raise ValueError(f"Invalid email address: {receiver}")
        if self.mail_host is None:
            raise ValueError("Mail host is not set. Cannot send email.")

        message = MIMEMultipart()
        message['Subject'] = Header(title, 'utf-8')
        message['From'] = f"{self.hostname} <{self.sender}>"
        message['To'] = Header("ToName", 'utf-8')

        # 添加邮件正文
        message.attach(MIMEText(content, 'plain', 'utf-8'))

        if attachments:
            for attachment in attachments:
                with open(attachment, 'rb') as f:
                    part = MIMEApplication(f.read())
                    part.add_header('Content-Disposition', 'attachment', filename=attachment)
                    message.attach(part)

        try:
            smtp_obj = smtplib.SMTP_SSL(self.mail_host, 465)
            smtp_obj.login(self.mail_user, self.mail_pass)
            smtp_obj.sendmail(self.sender, receivers, message.as_string())
            smtp_obj.quit()
            print("邮件发送成功")
        except smtplib.SMTPException as e:
            print(f"Error: 无法发送邮件. {e}")

if __name__ == "__main__":
    mail_user = "2220806351@qq.com"
    mail_pass = "vbpvkoxhdciqdjeg"
    # mail_user = "yuzhuowensjtu@163.com"
    # mail_pass = "MJk6pNbHfNsLwZTA"
    receivers = ['2220806351@qq.com']
    title = '标题'
    content = '内容'
    attachments = ['./test.md', './test.txt']

    email_sender = EmailSender(mail_user, mail_pass)
    print(EmailSender.__is_valid_email(mail_user))
    email_sender.send_mail(receivers, title, content, attachments)