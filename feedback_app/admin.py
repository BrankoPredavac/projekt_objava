from django.contrib import admin

from .models import Feedback, FeedbackAttachemnts

# Register your models here.

class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at","rating", "email", "phone", "comment_short", "loved_most_short", "attachments_count", )
    
    list_filter = ("rating", "created_at")
    search_fields = ("name", "email", "phone", "comment", "loved_most")
    readonly_fields = ("created_at", "attachments_count", "phone")
    
    date_hierarchy = "created_at"
    ordering = ("-rating", "created_at", )
    list_per_page=10
    
    actions = ("set_rating_5",)
    
    fieldsets = (
        ("Basic Info", {"fields": ("name", "rating", "created_at")}),
        ("Contact", {"fields": ("email", "phone")}),
        ("Feedback content", {"fields": ("comment", "loved_most")}),
        
        
    )
    
    def set_rating_5(self, request, queryset):
        updated = queryset.update(rating=5.0)
        self.message_user(request=request, message=f"{updated} ima rajting 5.0")
        
    set_rating_5.short_description = "Postavi oznacene feedbacke na rating 5.0"
    
    def attachments_count(self, obj):
        return obj.attachments.count()

    def comment_short(self, obj):
        if not obj.comment:
            "-"
        else:
            if len(obj.comment) > 60:
                return obj.comment[:60]
            else:
                return obj.comment
            
    def loved_most_short(self, obj):
        if not obj.loved_most:
            "-"
        else:
            if len(obj.loved_most) > 60:
                return obj.loved_most[:60]
            else:
                return obj.loved_most


admin.site.register(model_or_iterable=Feedback, admin_class=FeedbackAdmin)