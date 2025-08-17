from rest_framework import serializers
from .models import Follow, Notification

class FollowSerializer(serializers.ModelSerializer):
    follower_username = serializers.ReadOnlyField(source="follower.username")
    following_username = serializers.ReadOnlyField(source="following.username")


    class Meta:
        model = Follow
        fields = ["id", "follower", "follower_username", "following", "following_username", "created_at"]
        read_only_fields = ["follower"]



class NotificationSerializer(serializers.ModelSerializer):
    actor_username = serializers.ReadOnlyField(source="actor.username")

    class Meta:
        model = Notification
        fields = ["id", "user", "actor", "actor_username", "verb", "target_post", "created_at", "is_read"]
        read_only_fields = ["user", "actor", "created_at"]
