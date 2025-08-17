from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class ChatThread(models.Model):
    """
    A thread represents a conversation between two users.
    """
    participants = models.ManyToManyField(User, related_name="chat_threads")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Thread {self.id} - {[user.username for user in self.participants.all()]}"

class Message(models.Model):
    """
    A single message in a thread.
    """
    thread = models.ForeignKey(ChatThread, related_name="messages", on_delete=models.CASCADE)
    sender = models.ForeignKey(User, related_name="sent_messages", on_delete=models.CASCADE)
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message {self.id} from {self.sender.username}"
