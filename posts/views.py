from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from .models import Post, Comment, Like
from .serializers import (
    PostSerializer,
    PostDetailSerializer,
    CommentSerializer,
    CommentCreateSerializer,
)
from .permissions import IsOwnerOrReadOnly

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.select_related("author").prefetch_related("likes", "comments")
    permission_classes = [IsAuthenticated & IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["author"]


    def get_serializer_class(self):
        if self.action in ["retrieve"]:
            return PostDetailSerializer
        return PostSerializer


    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


    @action(methods=["post"], detail=True, permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        post = self.get_object()
        Like.objects.get_or_create(post=post, user=request.user)
        return Response({"detail": "liked"}, status=status.HTTP_200_OK)


    @action(methods=["post"], detail=True, permission_classes=[IsAuthenticated])
    def unlike(self, request, pk=None):
        post = self.get_object()
        Like.objects.filter(post=post, user=request.user).delete()
        return Response({"detail": "unliked"}, status=status.HTTP_200_OK)


    @action(methods=["get"], detail=True, permission_classes=[AllowAny])
    def likes(self, request, pk=None):
        post = self.get_object()
        users = post.likes.select_related("user").values("user__id", "user__username")
        return Response(list(users))



    @action(methods=["post"], detail=True, permission_classes=[IsAuthenticated])
    def comment(self, request, pk=None):
        post = self.get_object()
        serializer = CommentCreateSerializer(data=request.data, context={"request": request, "post": post})
        if not serializer.is_valid():
            print(serializer.errors)
        serializer.is_valid(raise_exception=True)
        comment = serializer.save()
        return Response(CommentSerializer(comment).data, status=status.HTTP_201_CREATED)



class CommentViewSet(mixins.DestroyModelMixin,
                     mixins.UpdateModelMixin,
                     mixins.RetrieveModelMixin,
                     viewsets.GenericViewSet):
    queryset = Comment.objects.select_related("author", "post")
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated & IsOwnerOrReadOnly]
