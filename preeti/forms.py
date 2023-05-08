from .models import *
from Django_Zomato.settings import EMAIL_HOST_USER


def form_sumbit(self, request):
    # code for submitting form
    customer.feedback_received(customer_name=self.request.user.username, customer_email=self.request.user.email,
                               from_email=EMAIL_HOST_USER, self=self)
    superuser = User.objects.get(is_superuser=True)
    User.send_to_admin(from_email=EMAIL_HOST_USER, admin_email=superuser.email, customer_name=self.request.username, self=self)
