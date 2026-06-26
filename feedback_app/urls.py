from django.urls import path
from . import views

urlpatterns = [
    path(route="", view=views.feedback_view, name="feedback_form"),
    path(route="thanks/", view=views.thank_you_view, name="feedback_thanks"),
]
