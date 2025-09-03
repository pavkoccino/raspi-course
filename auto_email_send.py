import yagmail

password = ''

with open('/home/admin/.local/share/.email_password', 'r') as f:
    password = f.read().rstrip()

yag = yagmail.SMTP('pekpavel96@gmail.com', password)

yag.send(
    to='pekpavel96@gmail.com',
    subject='Test Email',
    contents='This is a test email',
    attachments='attachment_test.txt'
)

print('Email sent successfully')