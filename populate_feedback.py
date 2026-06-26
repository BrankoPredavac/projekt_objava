import os
import django
import random
from faker import Faker
from decimal import Decimal
from django.core.files.base import ContentFile


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core_projekt.settings")
django.setup()

from feedback_app.models import Feedback, FeedbackAttachemnts

fake = Faker(locale="HR-hr")
FILENAME_EXTS = ["txt", "pdf", "jpg", "png"]

def random_rating():
    ratings = [Decimal(str(broj/2)) for broj in range(0,11)]
    return random.choice(ratings)

def make_fake_comment():
    return fake.paragraph(nb_sentences=4)

def make_fake_loved_most():
    return fake.sentence(nb_words=6)

def make_fake_email(domena=None):
    return fake.email(domain=domena) if domena else fake.email() 

def make_fake_phone():
    return fake.phone_number()

def make_fake_name():
    return fake.name()


def create_feedback_instance():
    fb = Feedback.objects.create(
        name=make_fake_name(),
        rating=random_rating(),
        comment=make_fake_comment(),
        loved_most=make_fake_loved_most(),
        email=make_fake_email(),
        phone=make_fake_phone()
    )
    
    return fb


def create_fake_file(filename:str):
    ext = filename.split(".")[-1]
    
    if ext in (".jpg", ".png"):
        data = fake.binary(length=1024)
    else:
        data = fake.paragraph(nb_sentences=10).encode("utf-8")
    
    return ContentFile(data, name=filename)

def create_attachment_for_feedback(feedback, index):
    ext = random.choice(FILENAME_EXTS)
    filename = f"attachment_{feedback.pk}_{index}.{ext}"
    content_file = create_fake_file(filename)
    att = FeedbackAttachemnts.objects.create(feedback=feedback, file=content_file)
    return att

def populate_database(n_feedback=50, max_attachments_per_feedback=3, attachment_probability=0.4):
    created=[]
    
    for feedback_index in range(n_feedback):
        fb = create_feedback_instance()
        created.append(fb)
        
        if random.random() < attachment_probability:
            num_attachments = random.randint(1, max_attachments_per_feedback)
            for index_attachment in range(num_attachments):
                create_attachment_for_feedback(feedback=fb, index=index_attachment+1)
            
        if (feedback_index % 10) ==0:
            print(f"Created {feedback_index+1} fedbecka")
            
    print("Fedbeci napravljeni")
    return created


if __name__ == "__main__":
    populate_database(n_feedback=100, max_attachments_per_feedback=4, attachment_probability=0.2)