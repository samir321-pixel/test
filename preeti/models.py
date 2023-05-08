from django.core.mail import send_mail


class customer():
    # fields
    def feedback_received(self, customer_name, customer_email, from_email):
        subject = "Feedback Recieved"
        message = "Hi {}, your Feedback Recieved".format(customer_name)
        try:
            send_mail(subject, message, from_email, [customer_email])
        except Exception as e:
            print(e)


class User()
    # fields:
    def send_to_admin(self, customer_name, admin_email, from_email):
        subject = "Customer applied Feedback"
        message = "Hi {}, Applied Feedback".format(customer_name)
        try:
            send_mail(subject, message, from_email, [admin_email])
        except Exception as e:
            print(e)
