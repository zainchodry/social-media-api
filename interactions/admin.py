from django.contrib import admin
from .models import Follow, Notification


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ("follower", "following", "created_at")
    search_fields = ("follower__username", "following__username")



@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("user", "verb", "is_read", "created_at")  
    list_filter = ("is_read",)
    search_fields = ("user__username", "verb") 
