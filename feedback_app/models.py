from django.db import models

# Create your models here.
class Feedback(models.Model):
    STAR_CHOIICES = [
        (0.0, "0"),
        (0.5, "0.5"),
        (1.0, "1"),
        (1.5, "1.5"),
        (2.0, "2"),
        (2.5, "2.5"),
        (3.0, "3"),
        (3.5, "3.5"),
        (4.0, "4"),
        (4.5, "4.5"),
        (5.0, "5"),
    ]

    name = models.CharField(max_length=120)
    rating = models.DecimalField(max_digits=2, decimal_places=1, null=True, blank=True)
    comment = models.TextField(blank=True)
    loved_most = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.name} - {self.rating} {self.comment} {self.loved_most} {self.email} {self.phone}"


def feedback_upload_path(instance, fiilename):
    return f"feedback_uploads/{instance.feedback_id}/{fiilename}"
    # return f"static"


class FeedbackAttachemnts(models.Model):
    feedback = models.ForeignKey(
        Feedback, on_delete=models.CASCADE, related_name="attachments"
    )

    file = models.FileField(upload_to=feedback_upload_path)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.file.name}"
