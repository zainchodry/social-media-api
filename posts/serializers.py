from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Post, Comment, Like


User = get_user_model()



class AuthorSlimSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username")



class LikeSerializer(serializers.ModelSerializer):
    user = AuthorSlimSerializer(read_only=True)

    class Meta:
        model = Like
        fields = ("id", "user", "created_at")



class CommentSerializer(serializers.ModelSerializer):
    author = AuthorSlimSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ("id", "author", "body", "created_at")




class PostSerializer(serializers.ModelSerializer):
    author = AuthorSlimSerializer(read_only=True)
    likes_count = serializers.IntegerField(source="likes.count", read_only=True)
    comments_count = serializers.IntegerField(source="comments.count", read_only=True)

    class Meta:
        model = Post
        fields = (
            "id",
            "author",
            "caption",
            "image",
            "created_at",
            "likes_count",
            "comments_count",
        )
        read_only_fields = ("id", "author", "likes_count", "comments_count", "created_at")




class PostDetailSerializer(PostSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    likes = LikeSerializer(many=True, read_only=True)

    class Meta(PostSerializer.Meta):
        fields = PostSerializer.Meta.fields + ("comments", "likes")



class CommentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ("id", "body")

    def create(self, validated_data):
        request = self.context.get("request")
        post = self.context["post"]
        return Comment.objects.create(
            post=post, author=request.user, **validated_data
        )
    
    