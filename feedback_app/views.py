from django.shortcuts import render, redirect
from decimal import Decimal, InvalidOperation
from django.core.exceptions import ValidationError
from .models import Feedback, FeedbackAttachemnts
from .forms import FeedbackForm



# Create your views here.
def feedback_view(request):

    if request.method == "POST":
        form = FeedbackForm(request.POST, request.FILES)
        if form.is_valid():
            feedback = Feedback.objects.create(
                name=form.cleaned_data["name"],
                rating=form.cleaned_data["rating"],
                comment=form.cleaned_data["comment"],
                loved_most=form.cleaned_data["loved_most"],
                email=form.cleaned_data["email"],
                phone=form.cleaned_data["phone"],
            )

            for file in request.FILES.getlist("attachemnts"):
                FeedbackAttachemnts.objects.create(feedback=feedback, file=file)

            return redirect(to="feedback_thanks")
    
        return render(
                    request=request,
                    template_name="feedback_app/feedback_form.html",
                    context={"form": form},
                )

    else:
        form = FeedbackForm(initial={"rating": "4.5"})
        return render(
            request=request,
            template_name="feedback_app/feedback_form.html",
            context={"form": form},
        )


def thank_you_view(request):
    return render(request=request, template_name="feedback_app/thank_you.html")
