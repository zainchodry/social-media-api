from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import ChatThread, Message
from .serializers import ChatThreadSerializer, MessageSerializer, CreateMessageSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

class ChatThreadViewSet(viewsets.ModelViewSet):
    serializer_class = ChatThreadSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ChatThread.objects.filter(participants=self.request.user)

    @action(detail=True, methods=["get"], permission_classes=[IsAuthenticated])
    def messages(self, request, pk=None):
        thread = self.get_object()
        messages = thread.messages.select_related("sender").order_by("created_at")
        return Response(MessageSerializer(messages, many=True).data)
    
    

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def send_message(self, request, pk=None):
        thread = self.get_object()
        serializer = CreateMessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        message = serializer.save(sender=request.user, thread=thread)
        return Response(MessageSerializer(message).data, status=status.HTTP_201_CREATED)


    @action(detail=False, methods=["post"], permission_classes=[IsAuthenticated])
    def start_chat(self, request):
        user_id = request.data.get("user_id")
        other_user = get_object_or_404(User, id=user_id)

        thread = ChatThread.objects.filter(participants=request.user).filter(participants=other_user).first()
        if not thread:
            thread = ChatThread.objects.create()
            thread.participants.set([request.user, other_user])

        return Response(ChatThreadSerializer(thread).data)
