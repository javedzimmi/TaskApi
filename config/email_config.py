from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from fastapi_mail import ConnectionConfig

conf = ConnectionConfig(
    MAIL_USERNAME="starrockaj3@gmail.com",
    MAIL_PASSWORD="qpjo vovc nird zunu",
    MAIL_FROM="starrockaj3@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",

    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,    

    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)

